/**
 * Sandbox for executed targets (Patch M step 5 / R-20).
 * Linux first: bwrap or unshare when available; other platforms record limitations.
 * Never claims isolation it cannot enforce. Requires CONTROLLED_EXECUTION + confirm.
 */
import { spawn } from 'node:child_process';
import { mkdtemp, rm, writeFile, readFile, access, mkdir } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join, resolve, relative, dirname } from 'node:path';
import { randomUUID } from 'node:crypto';
import { operatingMode } from './benchmark-gate.js';
export interface SandboxLimits {
    /** Wall-clock timeout for the whole tree (ms). Default 15_000. */
    timeoutMs?: number;
    /** Data-segment ceiling (RLIMIT_DATA) for the whole tree, applied with prlimit when the host has it. */
    memoryMaxBytes?: number;
    /** CPU share of the wall timeout, applied as an RLIMIT_CPU budget of timeout x percent with prlimit. */
    cpuQuotaPercent?: number;
}
export interface SandboxRequest {
    /** Absolute path of the program or interpreter. */
    command: string;
    args?: string[];
    /** Optional files to materialize under the scratch directory before run. */
    seedFiles?: Array<{
        relativePath: string;
        content: Buffer | string;
    }>;
    limits?: SandboxLimits;
    /** Operator must pass true; doubles as MCP confirm. */
    confirm: boolean;
    env?: Record<string, string>;
    /** Refuse to run unless bwrap or unshare is available (no process-group fallback). */
    requireIsolation?: boolean;
}
export interface SandboxMechanism {
    id: 'bwrap' | 'unshare' | 'process-group' | 'none';
    networkIsolated: boolean;
    scratchIsolated: boolean;
    detail: string;
}
export interface SandboxRunResult {
    exitCode: number | null;
    signal: string | null;
    stdout: string;
    stderr: string;
    /** True when stdout hit the in-memory character cap. */
    stdoutTruncated: boolean;
    /** True when stderr hit the in-memory character cap. */
    stderrTruncated: boolean;
    durationMs: number;
    scratchDir: string;
    mechanism: SandboxMechanism;
    limitations: string[];
    /** True when the process tree was killed due to timeout. */
    timedOut: boolean;
    /** True only for bwrap or unshare; process-group and none do not isolate. Callers must check it. */
    isolationEnforced?: boolean;
    /** False when memory or CPU limits were requested but could not be applied on this host. */
    limitsEnforced?: boolean;
}
async function which(bin: string): Promise<string | null> {
    const pathEnv = process.env.PATH ?? '';
    for (const dir of pathEnv.split(process.platform === 'win32' ? ';' : ':')) {
        if (!dir)
            continue;
        const candidate = join(dir, bin);
        try {
            await access(candidate);
            return candidate;
        }
        catch { /* next */ }
    }
    return null;
}
/** Probe which isolation mechanism this host can offer. */
async function probeUnshareWorks(bin: string): Promise<boolean> {
    try {
        const r = spawn(bin, ['-U', '-r', 'true'], { stdio: 'ignore' });
        const code = await new Promise<number | null>(resolve => {
            const t = setTimeout(() => {
                try {
                    r.kill('SIGKILL');
                }
                catch { /* ignore */ }
                resolve(null);
            }, 1500);
            r.on('exit', (c) => {
                clearTimeout(t);
                resolve(c);
            });
            r.on('error', () => {
                clearTimeout(t);
                resolve(null);
            });
        });
        return code === 0;
    }
    catch {
        return false;
    }
}
export async function detectSandboxMechanism(): Promise<SandboxMechanism> {
    if (process.platform === 'linux') {
        const bwrap = await which('bwrap');
        if (bwrap) {
            return {
                id: 'bwrap',
                networkIsolated: true,
                scratchIsolated: true,
                detail: `bubblewrap at ${bwrap}`
            };
        }
        const unshare = await which('unshare');
        if (unshare && await probeUnshareWorks(unshare)) {
            return {
                id: 'unshare',
                networkIsolated: true,
                scratchIsolated: false,
                detail: `unshare at ${unshare} (network namespace; scratch is host path)`
            };
        }
        return {
            id: 'process-group',
            networkIsolated: false,
            scratchIsolated: false,
            detail: 'No bwrap/unshare; process-group + timeout + scratch cwd only'
        };
    }
    if (process.platform === 'darwin') {
        return {
            id: 'process-group',
            networkIsolated: false,
            scratchIsolated: false,
            detail: 'macOS: sandbox-exec not wired; process-group + timeout + scratch cwd'
        };
    }
    return {
        id: 'process-group',
        networkIsolated: false,
        scratchIsolated: false,
        detail: 'Windows: Job Objects/AppContainer not wired; process-group + timeout + scratch cwd'
    };
}
function assertControlled(confirm: boolean): void {
    if (operatingMode() !== 'CONTROLLED_EXECUTION' || confirm !== true) {
        throw new Error('Sandbox execution requires REVERSE_MODE=CONTROLLED_EXECUTION and confirm=true.');
    }
}
function buildCommand(mechanism: SandboxMechanism, scratch: string, command: string, args: string[]): {
    cmd: string;
    args: string[];
} {
    if (mechanism.id === 'bwrap') {
        // Bind the command binary path so absolute paths (e.g. Node) stay visible.
        const cmdDir = resolve(command, '..');
        const bwrapArgs = [
            '--unshare-net',
            '--die-with-parent',
            '--tmpfs', '/tmp',
            '--bind', scratch, scratch,
            '--chdir', scratch,
            '--ro-bind', '/usr', '/usr',
            '--ro-bind', '/bin', '/bin',
            '--ro-bind', '/lib', '/lib',
            '--ro-bind-try', '/lib64', '/lib64',
            '--ro-bind-try', '/etc/resolv.conf', '/etc/resolv.conf',
            '--ro-bind-try', cmdDir, cmdDir,
            '--proc', '/proc',
            '--dev', '/dev',
            '--',
            command,
            ...args
        ];
        return { cmd: 'bwrap', args: bwrapArgs };
    }
    if (mechanism.id === 'unshare') {
        return {
            cmd: 'unshare',
            args: ['--net', '--map-root-user', command, ...args]
        };
    }
    return { cmd: command, args };
}
/** Resource limits that prlimit can enforce for the whole process tree; empty when none were asked. */
export function resourceLimitArgs(limits: SandboxLimits, timeoutMs: number): string[] {
    const args: string[] = [];
    if (limits.memoryMaxBytes !== undefined) {
        if (!Number.isFinite(limits.memoryMaxBytes) || limits.memoryMaxBytes <= 0)
            throw new Error('memoryMaxBytes must be a positive finite number');
        args.push(`--data=${Math.floor(limits.memoryMaxBytes)}`);
    }
    if (limits.cpuQuotaPercent !== undefined) {
        if (!Number.isFinite(limits.cpuQuotaPercent) || limits.cpuQuotaPercent <= 0 || limits.cpuQuotaPercent > 100)
            throw new Error('cpuQuotaPercent must be in (0, 100]');
        args.push(`--cpu=${Math.max(1, Math.ceil((timeoutMs / 1000) * (limits.cpuQuotaPercent / 100)))}`);
    }
    return args;
}
/**
 * Run a command inside the best available sandbox.
 * Always uses a unique scratch directory; kills the process group on timeout.
 */
export async function runInSandbox(req: SandboxRequest): Promise<SandboxRunResult> {
    assertControlled(req.confirm);
    const limits = req.limits ?? {};
    const timeoutMs = limits.timeoutMs ?? 15000;
    const mechanism = await detectSandboxMechanism();
    const limitations: string[] = [];
    if (!mechanism.networkIsolated)
        limitations.push('Network isolation is not enforced on this host.');
    if (!mechanism.scratchIsolated)
        limitations.push('Filesystem is not fully jailed; only cwd is set to the scratch directory.');
    if (mechanism.id === 'process-group')
        limitations.push(mechanism.detail);
    const isolationEnforced = mechanism.id === 'bwrap' || mechanism.id === 'unshare';
    if (req.requireIsolation === true && !isolationEnforced) {
        throw new Error(`Isolation was required but this host offers only ${mechanism.id}: ${mechanism.detail}`);
    }
    const limitArgs = resourceLimitArgs(limits, timeoutMs);
    const prlimit = limitArgs.length ? await which('prlimit') : null;
    const limitsEnforced = limitArgs.length === 0 || prlimit !== null;
    if (!limitsEnforced)
        limitations.push('memoryMaxBytes/cpuQuotaPercent were requested but prlimit is not available; they are not enforced.');
    const scratch = await mkdtemp(join(tmpdir(), 'reverse-sandbox-'));
    try {
        for (const seed of req.seedFiles ?? []) {
            const dest = resolve(scratch, seed.relativePath);
            const relToScratch = relative(scratch, dest);
            if (relToScratch.startsWith('..') || relToScratch === '..')
                throw new Error(`seed path escapes scratch: ${seed.relativePath}`);
            await mkdir(dirname(dest), { recursive: true });
            await writeFile(dest, seed.content);
        }
        const inner = buildCommand(mechanism, scratch, req.command, req.args ?? []);
        // prlimit wraps the whole tree, so the limits are inherited by the sandbox and every child.
        const built = prlimit ? { cmd: prlimit, args: [...limitArgs, '--', inner.cmd, ...inner.args] } : inner;
        const started = Date.now();
        const child = spawn(built.cmd, built.args, {
            cwd: scratch,
            env: {
                PATH: `${resolve(req.command, '..')}${process.platform === 'win32' ? ';' : ':'}${process.env.PATH ?? ''}`,
                HOME: scratch,
                TMPDIR: scratch,
                REVERSE_SCRATCH: scratch,
                ...(req.env ?? {})
            },
            stdio: ['ignore', 'pipe', 'pipe'],
            detached: true
        });
        let stdout = '';
        let stderr = '';
        let stdoutTruncated = false;
        let stderrTruncated = false;
        const STDOUT_CAP = 256000;
        const STDERR_CAP = 128000;
        child.stdout?.on('data', (c: Buffer) => {
            stdout += c.toString('utf8');
            if (stdout.length > STDOUT_CAP) {
                stdout = stdout.slice(0, STDOUT_CAP);
                stdoutTruncated = true;
            }
        });
        child.stderr?.on('data', (c: Buffer) => {
            stderr += c.toString('utf8');
            if (stderr.length > STDERR_CAP) {
                stderr = stderr.slice(0, STDERR_CAP);
                stderrTruncated = true;
            }
        });
        let timedOut = false;
        const timer = setTimeout(() => {
            timedOut = true;
            try {
                if (child.pid) {
                    // Prefer process-group kill when the child is group leader (detached: true).
                    try {
                        process.kill(-child.pid, 'SIGKILL');
                    }
                    catch {
                        try {
                            child.kill('SIGKILL');
                        }
                        catch { /* already dead */ }
                    }
                }
            }
            catch { /* already dead */ }
        }, timeoutMs);
        const exit = await new Promise<{
            code: number | null;
            signal: string | null;
        }>(resolveExit => {
            child.on('error', err => {
                stderr += String(err);
                resolveExit({ code: null, signal: null });
            });
            child.on('close', (code, signal) => {
                resolveExit({ code, signal });
            });
        });
        clearTimeout(timer);
        return {
            exitCode: exit.code,
            signal: exit.signal,
            stdout,
            stderr,
            stdoutTruncated,
            stderrTruncated,
            durationMs: Date.now() - started,
            scratchDir: scratch,
            mechanism,
            limitations,
            timedOut,
            isolationEnforced,
            limitsEnforced
        };
    }
    finally {
        // Keep scratch for the caller briefly? No — delete unless REVERSE_KEEP_SCRATCH.
        if (process.env.REVERSE_KEEP_SCRATCH !== '1') {
            await rm(scratch, { recursive: true, force: true }).catch(() => undefined);
        }
    }
}
/** Write a tiny probe script that tries network + outside write; used by capability tests. */
export async function writeIsolationProbe(dir: string): Promise<string> {
    const script = join(dir, `probe-${randomUUID().slice(0, 8)}.mjs`);
    const body = `
import { writeFileSync } from 'node:fs';
import net from 'node:net';
const scratch = process.env.REVERSE_SCRATCH || process.cwd();
try {
  writeFileSync(scratch + '/inside-ok.txt', 'ok');
} catch (e) {
  console.error('inside-write-failed', e);
}
try {
  writeFileSync('/tmp/reverse-sandbox-outside.txt', 'leak');
  console.log('OUTSIDE_WRITE_OK');
} catch {
  console.log('OUTSIDE_WRITE_BLOCKED');
}
const s = net.connect({ host: '1.1.1.1', port: 80, timeout: 800 }, () => {
  console.log('NETWORK_OK');
  s.destroy();
  process.exit(0);
});
s.on('error', () => { console.log('NETWORK_BLOCKED'); process.exit(0); });
s.on('timeout', () => { console.log('NETWORK_BLOCKED'); s.destroy(); process.exit(0); });
setTimeout(() => { console.log('NETWORK_BLOCKED'); process.exit(0); }, 1200);
`;
    await writeFile(script, body);
    return script;
}
export async function readScratchFile(scratchDir: string, relativePath: string): Promise<string | null> {
    try {
        return await readFile(join(scratchDir, relativePath), 'utf8');
    }
    catch {
        return null;
    }
}
