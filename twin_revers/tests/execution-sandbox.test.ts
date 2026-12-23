import assert from 'node:assert/strict';
import test from 'node:test';
import { detectSandboxMechanism, resourceLimitArgs, runInSandbox } from '../dist/execution-sandbox.js';
import { bootstrapExecutionEnvironments } from '../dist/execution-environment.js';
import { createWineEnvironment } from '../dist/execution-environment.js';
import { listExecutionEnvironments } from '../dist/execution-environment.js';
import { runWorksFailsMatrix } from '../dist/execution-environment.js';
const prevMode = process.env.REVERSE_MODE;
const auth = {
    basis: 'open_source' as const,
    licenseOrConsentReference: 'test-license',
    declaredBy: 'execution-sandbox.test',
    declaredAt: '2026-11-11T00:00:00.000Z'
};
test('sandbox refuses to run without CONTROLLED_EXECUTION and confirm', async () => {
    process.env.REVERSE_MODE = 'READ_ONLY';
    await assert.rejects(() => runInSandbox({
        command: process.execPath,
        args: ['-e', 'console.log(1)'],
        confirm: true
    }), /CONTROLLED_EXECUTION/);
    process.env.REVERSE_MODE = 'CONTROLLED_EXECUTION';
    await assert.rejects(() => runInSandbox({
        command: process.execPath,
        args: ['-e', 'console.log(1)'],
        confirm: false
    }), /confirm/);
});
test('sandbox runs a probe in a scratch directory with a real mechanism report', async () => {
    process.env.REVERSE_MODE = 'CONTROLLED_EXECUTION';
    const mechanism = await detectSandboxMechanism();
    assert.ok(['bwrap', 'unshare', 'process-group', 'none'].includes(mechanism.id));
    const probeBody = [
        "import net from 'node:net';",
        "const scratch = process.env.REVERSE_SCRATCH || process.cwd();",
        "try {",
        "  const fs = await import('node:fs');",
        "  fs.writeFileSync(scratch + '/inside-ok.txt', 'ok');",
        "} catch (e) {",
        "  console.error('inside-write-failed', e);",
        "}",
        "const s = net.connect({ host: '1.1.1.1', port: 80, timeout: 800 }, () => {",
        "  console.log('NETWORK_OK');",
        "  s.destroy();",
        "  process.exit(0);",
        "});",
        "s.on('error', () => { console.log('NETWORK_BLOCKED'); process.exit(0); });",
        "s.on('timeout', () => { console.log('NETWORK_BLOCKED'); s.destroy(); process.exit(0); });",
        "setTimeout(() => { console.log('NETWORK_BLOCKED'); process.exit(0); }, 1200);",
        ""
    ].join('\n');
    const r = await runInSandbox({
        command: process.execPath,
        args: ['probe.mjs'],
        seedFiles: [{ relativePath: 'probe.mjs', content: probeBody }],
        confirm: true,
        limits: { timeoutMs: 8000 }
    });
    assert.equal(typeof r.durationMs, 'number');
    assert.ok(r.mechanism.id);
    const out = r.stdout + r.stderr;
    if (!/NETWORK_(OK|BLOCKED)/.test(out)) {
        const msg = `probe exit=${r.exitCode} out=${out.slice(0, 120)}`;
        assert.ok(r.limitations.length > 0 || r.exitCode !== 0, msg);
    }
    if (r.mechanism.networkIsolated && /NETWORK_/.test(out))
        assert.match(out, /NETWORK_BLOCKED/);
    if (!r.mechanism.networkIsolated)
        assert.ok(r.limitations.length > 0);
});
test('wine/dosbox/qemu adapters report unsupported when binary is absent', async () => {
    bootstrapExecutionEnvironments();
    const names = listExecutionEnvironments().map(e => e.name);
    assert.ok(names.includes('wine'));
    assert.ok(names.includes('dosbox'));
    assert.ok(names.includes('qemu'));
    const prevPath = process.env.PATH;
    process.env.PATH = '/nonexistent-reverse-path';
    try {
        const wine = createWineEnvironment();
        assert.equal(await wine.available(), false);
        const r = await wine.run('/tmp/nope.exe', { confirm: true, authorization: auth });
        assert.ok(r.limitations.some(l => /not installed/i.test(l)));
    }
    finally {
        process.env.PATH = prevPath;
    }
});
test('legacy execution matrix refuses without authorization', async () => {
    process.env.REVERSE_MODE = 'CONTROLLED_EXECUTION';
    await assert.rejects(() => runWorksFailsMatrix(['/tmp/fixture.exe'], { confirm: true }), /authorization/i);
});
test('works/fails matrix marks missing engines as unsupported', async () => {
    process.env.REVERSE_MODE = 'CONTROLLED_EXECUTION';
    const prevPath = process.env.PATH;
    process.env.PATH = '/nonexistent-reverse-path';
    try {
        const cells = await runWorksFailsMatrix(['/tmp/fixture.exe'], {
            confirm: true,
            limits: { timeoutMs: 3000 },
            authorization: auth
        });
        assert.ok(cells.length >= 3);
        assert.ok(cells.every((c: {
            outcome: string;
        }) => c.outcome === 'unsupported' || c.outcome === 'error'));
    }
    finally {
        process.env.PATH = prevPath;
    }
});
test.after(() => {
    if (prevMode === undefined)
        delete process.env.REVERSE_MODE;
    else
        process.env.REVERSE_MODE = prevMode;
});
test('memory and CPU limits are enforced for the whole tree when prlimit exists, and reported otherwise', async () => {
    process.env.REVERSE_MODE = 'CONTROLLED_EXECUTION';
    assert.deepEqual(resourceLimitArgs({}, 15000), []);
    assert.deepEqual(resourceLimitArgs({ memoryMaxBytes: 1024, cpuQuotaPercent: 50 }, 10000), ['--data=1024', '--cpu=5']);
    assert.throws(() => resourceLimitArgs({ memoryMaxBytes: Number.POSITIVE_INFINITY }, 1000), /memoryMaxBytes/);
    assert.throws(() => resourceLimitArgs({ cpuQuotaPercent: 0 }, 1000), /cpuQuotaPercent/);
    const big = await runInSandbox({
        command: process.execPath,
        args: ['-e', 'const b = Buffer.alloc(600 * 1024 * 1024, 1); console.log("allocated", b.length)'],
        limits: { timeoutMs: 20000, memoryMaxBytes: 300 * 1024 * 1024 },
        confirm: true
    });
    if (big.limitsEnforced) {
        assert.notEqual(big.exitCode, 0, 'a 600 MiB allocation must fail under a 300 MiB data limit');
    }
    else {
        assert.ok(big.limitations.some(item => item.includes('prlimit is not available')));
    }
    const spin = await runInSandbox({
        command: process.execPath,
        args: ['-e', 'let x = 0; for (;;) { x++; }'],
        limits: { timeoutMs: 8000, cpuQuotaPercent: 25 },
        confirm: true
    });
    if (spin.limitsEnforced) {
        assert.equal(spin.timedOut, false, 'the CPU budget (2 s) must stop the loop before the 8 s wall timeout');
        assert.notEqual(spin.exitCode, 0);
    }
});
test('requireIsolation refuses hosts that offer only a process group', async () => {
    process.env.REVERSE_MODE = 'CONTROLLED_EXECUTION';
    const mechanism = await detectSandboxMechanism();
    const run = () => runInSandbox({ command: process.execPath, args: ['-e', '0'], requireIsolation: true, confirm: true });
    if (mechanism.id === 'bwrap' || mechanism.id === 'unshare') {
        assert.equal((await run()).isolationEnforced, true);
    }
    else {
        await assert.rejects(run, /Isolation was required/);
    }
});
