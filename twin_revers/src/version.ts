import { readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

// Resolve the canonical repository VERSION file from both src/ and the compiled dist/ tree.
const repositoryRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const VERSION = readFileSync(path.join(repositoryRoot, 'VERSION'), 'utf8').trim();
