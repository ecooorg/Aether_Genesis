import { spawnSync } from 'node:child_process';
import { cp, mkdtemp, mkdir, readFile, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const version = (await readFile(path.join(root, 'VERSION'), 'utf8')).trim();
if (!/^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$/.test(version)) {
    throw new Error('Root VERSION must contain a stable SemVer MAJOR.MINOR.PATCH value');
}

const manifest = JSON.parse(await readFile(path.join(root, 'package.json'), 'utf8'));
const lock = JSON.parse(await readFile(path.join(root, 'package-lock.json'), 'utf8'));
manifest.version = version;
for (const lifecycle of ['prepare', 'prepack', 'postpack', 'prepublish', 'prepublishOnly']) {
    delete manifest.scripts?.[lifecycle];
}
lock.version = version;
lock.packages[''].version = version;

const stage = await mkdtemp(path.join(os.tmpdir(), 'reverse-npm-pack-'));
const destination = path.resolve(root, process.argv[2] ?? 'dist-packages');
try {
    await mkdir(destination, { recursive: true });
    await writeFile(path.join(stage, 'package.json'), JSON.stringify(manifest, null, 2) + '\n');
    await writeFile(path.join(stage, 'package-lock.json'), JSON.stringify(lock, null, 2) + '\n');
    await writeFile(path.join(stage, 'VERSION'), version + '\n');

    for (const entry of manifest.files ?? []) {
        await cp(path.join(root, entry), path.join(stage, entry), { recursive: true });
    }
    for (const entry of ['README.md', 'LICENSE']) {
        try {
            await cp(path.join(root, entry), path.join(stage, entry));
        } catch (error) {
            if (error?.code !== 'ENOENT') throw error;
        }
    }

    const packed = spawnSync('npm', ['pack', '--ignore-scripts', '--pack-destination', destination], {
        cwd: stage,
        env: process.env,
        stdio: 'inherit',
    });
    if (packed.error) throw packed.error;
    if (packed.status !== 0) process.exitCode = packed.status ?? 1;
} finally {
    await rm(stage, { recursive: true, force: true });
}
