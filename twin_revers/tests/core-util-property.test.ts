/**
 * Property tests for core-util (test-lane evolution may edit it since 4.105): for random content and sizes, the
 * stored evidence hash equals node:crypto's digest of the bytes, and JSON storage round-trips any JSON value.
 */
import test from 'node:test';
import assert from 'node:assert/strict';
import fc from 'fast-check';
import { createHash } from 'node:crypto';
import { mkdtemp, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { atomicWriteJson, fileEvidence, readJson, sha256 } from '../dist/core-util.js';
const SEED = 0x0c07e017;
async function inTemp(run: (dir: string) => Promise<void>) {
    const dir = await mkdtemp(path.join(os.tmpdir(), 'core-util-prop-'));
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
test('fileEvidence sha256 equals the digest of the file bytes for random contents across chunk boundaries', async () => {
    await inTemp(async (dir) => {
        const sizes = fc.integer({ min: 0, max: 4 * 65536 + 3 }), seeds = fc.integer({ min: 0, max: 255 });
        await fc.assert(fc.asyncProperty(sizes, seeds, async (size, seed) => {
            const data = Buffer.alloc(size);
            for (let i = 0; i < size; i += 1)
                data[i] = (seed + i * 31) & 0xff;
            const file = path.join(dir, 'blob.bin');
            await writeFile(file, data);
            const ref = await fileEvidence(file);
            assert.equal(ref.sha256, createHash('sha256').update(data).digest('hex'));
            assert.equal(ref.sha256, sha256(data));
            assert.equal(ref.details.sizeBytes, size);
        }), { seed: SEED, numRuns: 40 });
    });
});
test('atomicWriteJson then readJson round-trips any JSON value', async () => {
    await inTemp(async (dir) => {
        await fc.assert(fc.asyncProperty(fc.jsonValue(), async (value) => {
            const file = path.join(dir, 'value.json');
            await atomicWriteJson(file, value);
            assert.deepEqual(await readJson(file), JSON.parse(JSON.stringify(value)));
        }), { seed: SEED, numRuns: 60 });
    });
});
