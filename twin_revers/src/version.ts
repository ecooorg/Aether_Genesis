import { readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
// This is the only runtime version accessor; the repository-root VERSION file is authoritative.
const repositoryRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const VERSION = readFileSync(path.join(repositoryRoot, 'VERSION'), 'utf8').trim();
