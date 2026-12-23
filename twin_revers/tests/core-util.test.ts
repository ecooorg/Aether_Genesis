import test from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { mkdtemp, mkdir, readdir, readFile, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { atomicWriteJson, execTimeoutMs, fileEvidence, readJson, saveJson, sha256, storeDir } from '../dist/core-util.js';
// Behaviour pins for core-util: hashing, evidence references and atomic JSON storage. Test-lane evolution may edit
// this file (M-04 spends its exact operations here), so every exported behaviour is pinned on real files.
async function withHome(run: (dir: string) => Promise<void>) {
    const dir = await mkdtemp(path.join(os.tmpdir(), 'core-util-'));
    const previous = process.env.REVERSE_HOME;
    process.env.REVERSE_HOME = path.join(dir, 'home');
    try {
        await run(dir);
    }
    finally {
        if (previous === undefined)
            delete process.env.REVERSE_HOME;
        else
            process.env.REVERSE_HOME = previous;
        await rm(dir, { recursive: true, force: true });
    }
}
test('sha256 hashes strings and buffers identically to node:crypto', () => {
    assert.equal(sha256('abc'), 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad');
    assert.equal(sha256(Buffer.from('abc')), sha256('abc'));
});
test('storeDir follows REVERSE_HOME', async () => {
    await withHome(async (dir) => { assert.equal(storeDir(), path.join(dir, 'home')); });
});
test('atomicWriteJson writes pretty JSON with a trailing newline and leaves no temporary file', async () => {
    await withHome(async (dir) => {
        const file = path.join(dir, 'nested', 'value.json');
        await atomicWriteJson(file, { b: 1, a: [1, 2] });
        assert.equal(await readFile(file, 'utf8'), JSON.stringify({ b: 1, a: [1, 2] }, null, 2) + '\n');
        assert.deepEqual(await readdir(path.dirname(file)), ['value.json']);
        await atomicWriteJson(file, { replaced: true });
        assert.deepEqual(await readJson(file), { replaced: true });
    });
});
test('saveJson stores by id under the store kind and readJson reads it back', async () => {
    await withHome(async (dir) => {
        const file = await saveJson('things', { id: 'fixed-id', value: 3 });
        assert.equal(file, path.join(dir, 'home', 'things', 'fixed-id.json'));
        assert.deepEqual(await readJson(file), { id: 'fixed-id', value: 3 });
        const generated = await saveJson('things', { value: 4 });
        assert.match(path.basename(generated), /^[0-9a-f-]{36}\.json$/);
    });
});
test('fileEvidence hashes a file (empty, small and multi-chunk) and stores the reference', async () => {
    await withHome(async (dir) => {
        for (const size of [0, 5, 3 * 65536 + 17]) {
            const file = path.join(dir, `f-${size}.bin`);
            const data = Buffer.alloc(size, 7);
            await writeFile(file, data);
            const ref = await fileEvidence(file);
            assert.equal(ref.kind, 'file');
            assert.equal(ref.sha256, createHash('sha256').update(data).digest('hex'));
            assert.equal(ref.details.sizeBytes, size);
            assert.equal(ref.source, path.resolve(file));
            const stored = await readJson(ref.details.artifactPath);
            assert.equal(stored.sha256, ref.sha256);
            assert.equal(stored.id, ref.id);
        }
    });
});
test('fileEvidence on a directory has no hash', async () => {
    await withHome(async (dir) => {
        const sub = path.join(dir, 'sub');
        await mkdir(sub);
        const ref = await fileEvidence(sub);
        assert.equal(ref.kind, 'directory');
        assert.equal('sha256' in ref, false);
    });
});
test('fileEvidence rejects a missing path', async () => {
    await withHome(async (dir) => { await assert.rejects(fileEvidence(path.join(dir, 'missing'))); });
});
test('execTimeoutMs honours REVERSE_EXEC_TIMEOUT_MS within 1..120000', () => {
    const previous = process.env.REVERSE_EXEC_TIMEOUT_MS;
    try {
        delete process.env.REVERSE_EXEC_TIMEOUT_MS;
        assert.equal(execTimeoutMs(500), 500);
        process.env.REVERSE_EXEC_TIMEOUT_MS = '2500';
        assert.equal(execTimeoutMs(500), 2500);
        process.env.REVERSE_EXEC_TIMEOUT_MS = '999999';
        assert.equal(execTimeoutMs(500), 120000);
        process.env.REVERSE_EXEC_TIMEOUT_MS = '-3';
        assert.equal(execTimeoutMs(500), 500);
    }
    finally {
        if (previous === undefined)
            delete process.env.REVERSE_EXEC_TIMEOUT_MS;
        else
            process.env.REVERSE_EXEC_TIMEOUT_MS = previous;
    }
});
