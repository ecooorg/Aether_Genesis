// Behaviour of the authenticated chat API Worker (aether-api/worker.js) against an in-memory KV (audit 2026-12-18).
import test from 'node:test';
import assert from 'node:assert/strict';
import worker from '../aether-api/worker.js';

const SECRET = 'workflow-secret';
function kv(failing = false) {
  const store = new Map();
  return {
    store,
    writes: 0,
    lists: [],
    async list({ prefix, limit = 1000, cursor }) {
      if (failing) throw new Error('down');
      const all = [...store.keys()].filter(k => k.startsWith(prefix)).sort();
      const start = cursor ? Number(cursor) : 0, page = all.slice(start, start + limit);
      this.lists.push({ prefix, limit, returned: page.length });
      const done = start + page.length >= all.length;
      return { keys: page.map(name => ({ name })), list_complete: done, cursor: done ? undefined : String(start + page.length) };
    },
    async get(key) { if (failing) throw new Error('down'); return store.has(key) ? store.get(key) : null; },
    async put(key, value) { this.writes++; store.set(key, value); },
  };
}
const env = (over = {}) => ({ AETHER_CHAT: kv(), SESSION_ENCRYPTION_KEY: 'k'.repeat(32), AETHER_WORKFLOW_SECRET: SECRET, GIT_SHA: 'abc123', ...over });
const result = (e, body, init = {}) => worker.fetch(new Request('https://chat.test/api/result', {
  method: 'POST', headers: { Authorization: 'Bearer ' + SECRET, 'Content-Type': 'application/json' }, body: JSON.stringify(body), ...init,
}), e);

test('health reports the deployed commit without a session', async () => {
  const res = await worker.fetch(new Request('https://chat.test/health'), env());
  assert.deepEqual(await res.json(), { ok: true, service: 'aether-chat-api', commit: 'abc123' });
});

test('a storage failure is a 503, not an empty history', async () => {
  const res = await result(env({ AETHER_CHAT: kv(true) }), { message_id: 'x', reply: 'hi' });
  assert.equal(res.status, 503);
  assert.equal((await res.json()).error, 'storage_unavailable');
});

test('an oversized result body is refused after a bounded read, without Content-Length', async () => {
  let pulled = 0;
  const body = new ReadableStream({ pull(c) { pulled++; if (pulled > 200) return c.close(); c.enqueue(new Uint8Array(4096)); } });
  const res = await worker.fetch(new Request('https://chat.test/api/result', {
    method: 'POST', body, duplex: 'half', headers: { Authorization: 'Bearer ' + SECRET },
  }), env());
  assert.equal(res.status, 413);
  assert.ok(pulled < 20, 'stream cancelled early, pulled ' + pulled);
});

test('a result writes only the answered message and one deterministic reply; a duplicate adds nothing', async () => {
  const e = env();
  // seed one queued user message through the same sealing code: send cannot run here (no session), so use the
  // worker's own result path on a record written by a first result attempt
  const { webcrypto } = await import('node:crypto');
  const key = await webcrypto.subtle.importKey('raw', await webcrypto.subtle.digest('SHA-256', new TextEncoder().encode(e.SESSION_ENCRYPTION_KEY)), { name: 'AES-GCM' }, false, ['encrypt']);
  const seal = async value => {
    const iv = webcrypto.getRandomValues(new Uint8Array(12));
    const data = new Uint8Array(await webcrypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(JSON.stringify(value))));
    return Buffer.from([...iv, ...data]).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  };
  const id = 't' + String(Date.now()).padStart(13, '0') + '-u1';
  const other = 't' + String(Date.now() - 5000).padStart(13, '0') + '-u0';
  e.AETHER_CHAT.store.set('message:ecooorg:' + other, await seal({ id: other, role: 'user', content: 'older', created_at: new Date(Date.now() - 5000).toISOString(), status: 'queued' }));
  e.AETHER_CHAT.store.set('message:ecooorg:' + id, await seal({ id, role: 'user', content: 'hello', created_at: new Date().toISOString(), status: 'queued' }));
  e.AETHER_CHAT.store.set('message:ecooorg:corrupt', 'not-a-sealed-record');
  const [a, b] = await Promise.all([result(e, { message_id: id, reply: 'answer' }), result(e, { message_id: id, reply: 'answer' })]);
  assert.deepEqual([a.status, b.status], [200, 200]);
  const replies = [...e.AETHER_CHAT.store.keys()].filter(k => k.includes('-reply-' + id));
  assert.equal(replies.length, 1, 'concurrent duplicate results share one reply key');
  // 4.110: with direct reads (4.107) the second concurrent result may already see the reply and write nothing,
  // so 2 or 4 writes are both correct; never more than the message and its reply per result.
  assert.ok([2, 4].includes(e.AETHER_CHAT.writes), 'each result writes the message and its reply only, never the rest of the history');
  const again = await result(e, { message_id: id, reply: 'answer' });
  assert.equal((await again.json()).duplicate, true);
});

test('history reads only the newest 100 records with one bounded list call (remark B)', async () => {
  const e = env();
  const { webcrypto } = await import('node:crypto');
  const key = await webcrypto.subtle.importKey('raw', await webcrypto.subtle.digest('SHA-256', new TextEncoder().encode(e.SESSION_ENCRYPTION_KEY)), { name: 'AES-GCM' }, false, ['encrypt']);
  const seal = async value => {
    const iv = webcrypto.getRandomValues(new Uint8Array(12));
    const data = new Uint8Array(await webcrypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(JSON.stringify(value))));
    return Buffer.from([...iv, ...data]).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  };
  const base = Date.now() - 1_000_000;
  for (let i = 0; i < 130; i += 1) {
    const ms = base + i * 1000, id = 'r' + String(9999999999999 - ms).padStart(13, '0') + '-m' + i;
    e.AETHER_CHAT.store.set('message:ecooorg:' + id, await seal({ id, role: 'user', content: 'm' + i, created_at: new Date(ms).toISOString(), status: 'completed' }));
  }
  const legacy = 't' + String(base - 5000).padStart(13, '0') + '-old';
  e.AETHER_CHAT.store.set('message:ecooorg:' + legacy, await seal({ id: legacy, role: 'user', content: 'old', created_at: new Date(base - 5000).toISOString() }));
  const cookie = 'aether_session=' + await seal({ login: 'ecooorg', exp: Date.now() + 60000 });
  const res = await worker.fetch(new Request('https://chat.test/api/messages', { headers: { Cookie: cookie } }), e);
  assert.equal(res.status, 200);
  const { messages } = await res.json();
  assert.equal(messages.length, 100);
  assert.deepEqual([messages[0].content, messages[99].content], ['m30', 'm129'], 'the newest 100, oldest first');
  assert.deepEqual(e.AETHER_CHAT.lists, [{ prefix: 'message:ecooorg:r', limit: 100, returned: 100 }], 'no full key enumeration');
});

test('while fewer than 100 new-style records exist, legacy ids are still read', async () => {
  const e = env();
  const { webcrypto } = await import('node:crypto');
  const key = await webcrypto.subtle.importKey('raw', await webcrypto.subtle.digest('SHA-256', new TextEncoder().encode(e.SESSION_ENCRYPTION_KEY)), { name: 'AES-GCM' }, false, ['encrypt']);
  const seal = async value => {
    const iv = webcrypto.getRandomValues(new Uint8Array(12));
    const data = new Uint8Array(await webcrypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(JSON.stringify(value))));
    return Buffer.from([...iv, ...data]).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  };
  const now = Date.now(), newId = 'r' + String(9999999999999 - now).padStart(13, '0') + '-n', oldId = 't' + String(now - 9000).padStart(13, '0') + '-o';
  e.AETHER_CHAT.store.set('message:ecooorg:' + newId, await seal({ id: newId, role: 'user', content: 'new', created_at: new Date(now).toISOString() }));
  e.AETHER_CHAT.store.set('message:ecooorg:' + oldId, await seal({ id: oldId, role: 'user', content: 'old', created_at: new Date(now - 9000).toISOString() }));
  e.AETHER_CHAT.store.set('message:ecooorg:4f1c-uuid', await seal({ id: '4f1c-uuid', role: 'user', content: 'uuid', created_at: new Date(now - 20000).toISOString() }));
  const cookie = 'aether_session=' + await seal({ login: 'ecooorg', exp: Date.now() + 60000 });
  const res = await worker.fetch(new Request('https://chat.test/api/messages', { headers: { Cookie: cookie } }), e);
  assert.deepEqual((await res.json()).messages.map(m => m.content), ['uuid', 'old', 'new']);
});

test('export returns every record decrypted only for the Aether_Lab data-archive OIDC token (2026-12-19)', async () => {
  const e = env();
  const { webcrypto } = await import('node:crypto');
  const pair = await webcrypto.subtle.generateKey({ name: 'RSASSA-PKCS1-v1_5', modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]), hash: 'SHA-256' }, true, ['sign', 'verify']);
  const jwk = { ...(await webcrypto.subtle.exportKey('jwk', pair.publicKey)), kid: 'k1' };
  const b64 = value => Buffer.from(value).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  const jwt = async claims => {
    const head = b64(JSON.stringify({ alg: 'RS256', kid: 'k1' })), body = b64(JSON.stringify(claims));
    const sig = new Uint8Array(await webcrypto.subtle.sign('RSASSA-PKCS1-v1_5', pair.privateKey, new TextEncoder().encode(head + '.' + body)));
    return head + '.' + body + '.' + b64(sig);
  };
  const good = { iss: 'https://token.actions.githubusercontent.com', aud: 'aether-chat-export', exp: Math.floor(Date.now() / 1000) + 300,
    ref: 'refs/heads/main', job_workflow_ref: 'ecooorg/Aether_Lab/.github/workflows/data-archive.yml@refs/heads/main' };
  const original = globalThis.fetch;
  globalThis.fetch = async () => new Response(JSON.stringify({ keys: [jwk] }));
  try {
    const call = async token => worker.fetch(new Request('https://chat.test/api/export', token ? { headers: { Authorization: 'Bearer ' + token } } : {}), e);
    assert.equal((await call(null)).status, 403);
    assert.equal((await call(await jwt({ ...good, aud: 'other' }))).status, 403);
    assert.equal((await call(await jwt({ ...good, job_workflow_ref: 'ecooorg/Evil/.github/workflows/x.yml@refs/heads/main' }))).status, 403);
    const forged = (await jwt(good)).split('.'); forged[1] = b64(JSON.stringify({ ...good, exp: good.exp + 1 }));
    assert.equal((await call(forged.join('.'))).status, 403);
    const res = await call(await jwt(good));
    assert.equal(res.status, 200);
    assert.ok(Array.isArray((await res.json()).messages));
  } finally {
    globalThis.fetch = original;
  }
});


async function ownerCookie(e) {
  const { webcrypto } = await import('node:crypto');
  const key = await webcrypto.subtle.importKey('raw', await webcrypto.subtle.digest('SHA-256', new TextEncoder().encode(e.SESSION_ENCRYPTION_KEY)), { name: 'AES-GCM' }, false, ['encrypt']);
  const iv = webcrypto.getRandomValues(new Uint8Array(12));
  const data = new Uint8Array(await webcrypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(JSON.stringify({ login: 'ecooorg', exp: Date.now() + 60000 }))));
  return 'aether_session=' + Buffer.from([...iv, ...data]).toString('base64url');
}

test('diagnostics publishing is webhook-only and stores an encrypted derived snapshot', async () => {
  const e = env();
  const snapshot = { schema: 'aether-diagnostics@1', generated_at: new Date().toISOString(), agents: { reverse: {}, genesis: {} } };
  const call = authorization => worker.fetch(new Request('https://chat.test/api/diagnostics/publish', {
    method: 'POST', headers: { 'Content-Type': 'application/json', ...(authorization ? { Authorization: authorization } : {}) },
    body: JSON.stringify(snapshot),
  }), e);
  assert.equal((await call(null)).status, 401);
  const response = await call('Bearer ' + SECRET);
  assert.equal(response.status, 200);
  assert.equal((await response.json()).ok, true);
  assert.ok(e.AETHER_CHAT.store.get('diagnostics:latest'));
  assert.equal(e.AETHER_CHAT.store.get('diagnostics:latest').includes('aether-diagnostics@1'), false);
});

test('diagnostics reads require the owner session and return the latest snapshot', async () => {
  const e = env();
  const snapshot = { schema: 'aether-diagnostics@1', generated_at: new Date().toISOString(), agents: { reverse: { attempts: 9 }, genesis: { generation: 3 } } };
  const publish = await worker.fetch(new Request('https://chat.test/api/diagnostics/publish', {
    method: 'POST', headers: { Authorization: 'Bearer ' + SECRET, 'Content-Type': 'application/json' }, body: JSON.stringify(snapshot),
  }), e);
  assert.equal(publish.status, 200);
  assert.equal((await worker.fetch(new Request('https://chat.test/api/diagnostics'), e)).status, 401);
  const cookie = await ownerCookie(e);
  const allowed = await worker.fetch(new Request('https://chat.test/api/diagnostics', { headers: { Cookie: cookie } }), e);
  assert.equal(allowed.status, 200);
  assert.deepEqual((await allowed.json()).snapshot, snapshot);
});

test('diagnostics refresh dispatches at most one read-only collector when the cache is stale', async () => {
  const e = env(), cookie = await ownerCookie(e), original = globalThis.fetch, calls = [];
  globalThis.fetch = async (url, init = {}) => {
    calls.push({ url: String(url), method: init.method || 'GET' });
    if (String(url).includes('/actions/workflows/aether_diagnostics.yml/runs?')) return new Response(JSON.stringify({ workflow_runs: [] }), { status: 200 });
    if (String(url).endsWith('/actions/workflows/aether_diagnostics.yml/dispatches')) return new Response(null, { status: 204 });
    throw new Error('unexpected_fetch');
  };
  try {
    const request = () => worker.fetch(new Request('https://chat.test/api/diagnostics/refresh', {
      method: 'POST', headers: { Cookie: cookie, Origin: 'https://chat.test', 'Content-Type': 'application/json' }, body: '{}',
    }), e);
    const first = await request();
    assert.equal(first.status, 202);
    assert.equal((await first.json()).dispatched, true);
    const second = await request();
    assert.equal(second.status, 200);
    assert.equal((await second.json()).dispatched, false);
    assert.equal(calls.filter(item => item.method === 'POST').length, 1);
  } finally { globalThis.fetch = original; }
});
