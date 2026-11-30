// world-today-20261129 — entrypoint for make.fun's
// "Sum up 29 November's world news in one image" bounty (news-image-20261129).
//
// The entry image is pre-rendered by scripts/render.py and shipped in this
// repository as assets/entry.png. This program does no network access and no
// re-rendering: it copies that file to the output directory and verifies the
// copy byte-for-byte (SHA-256) so both grader runs produce identical bytes.
//
// Run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from "node:crypto";
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(repoRoot, "assets", "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outputPath = join(outputDir, "entry.png");

function sha256(path: string): string {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

mkdirSync(outputDir, { recursive: true });

// Guard: the shipped file must be a whole PNG within the gate's 1 MiB cap.
const sourceBytes = readFileSync(sourcePath);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!sourceBytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error(`assets/entry.png is not a PNG file (bad magic bytes)`);
}
if (sourceBytes.length > 1_048_576) {
  throw new Error(
    `assets/entry.png is ${sourceBytes.length} bytes, over the 1 MiB gate limit`,
  );
}

copyFileSync(sourcePath, outputPath);

const sourceHash = sha256(sourcePath);
const outputHash = sha256(outputPath);
if (sourceHash !== outputHash) {
  throw new Error(
    `entry.png copy mismatch: source ${sourceHash} != output ${outputHash}`,
  );
}

const size = statSync(outputPath).size;
console.log(`Wrote ${outputPath} (${size} bytes, sha256 ${outputHash})`);
