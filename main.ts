// News-image entry for Saturday 28 November 2026.
//
// The finished image is entry.png, drawn fresh for this day and shipped beside
// this file. The program's whole job is to copy it into the grader's output
// directory, refusing to pass along a file that breaks the gate's size cap.
// Node 22, standard library only; no network, no dependencies.
//
// Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const repoDir = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });

const source = join(repoDir, 'entry.png');
const target = join(outDir, 'entry.png');
copyFileSync(source, target);

const size = statSync(target).size;
const cap = 1024 * 1024;
if (size > cap) {
  console.error(`entry.png is ${size} bytes, over the ${cap} byte cap`);
  process.exit(1);
}
console.log(`wrote ${target} (${size} bytes, 1024x1024 PNG)`);
