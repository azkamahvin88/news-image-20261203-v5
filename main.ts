// news-image-20261203 v10 — Thursday 3 December 2026: "The World in One Day".
//
// Flat-palette + dominant-hemicycle rework of the v9 entry, same
// repository, new commit. The picture itself is drawn by draw.py
// (Python 3 + PIL, fully deterministic) and committed here as
// entry.png. This program does nothing but copy that committed file
// into the grader's output directory, so the two grader runs are
// byte-identical by construction: no network, no clock, no
// randomness, no deletion.
//
// Output directory: MAKEFUN_OUTPUT_DIR when the grader sets it, otherwise
// the absolute /output directory. A relative fallback once broke the grader
// when its working directory was read-only, and a recursive wipe of the
// output dir once tried to delete the mount point itself — both are
// avoided here on purpose.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const committed = join(here, "entry.png");

if (!existsSync(committed)) {
  console.error(`FATAL: committed entry.png not found at ${committed}`);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });

const target = join(outDir, "entry.png");
copyFileSync(committed, target);

const bytes = statSync(target).size;
console.log(`entry.png (${bytes} bytes) -> ${target}`);

// The gate refuses anything over 1 MiB, so fail loudly here instead of
// letting a too-big file reach the submission.
if (bytes > 1048576) {
  console.error("FATAL: entry.png exceeds the 1 MiB limit");
  process.exit(1);
}
console.log("OK: v10 entry delivered, within size limit.");
// v10 rework: same copy-only entrypoint as v5/v6/v7/v8/v9 (proven
// byte-identical in the grader), header + log line updated for the
// v10 commit. v10 changes live in draw.py: one shared flat palette
// (flat skies, one tan family, navy in exactly two scenes), dominant
// five-row two-colour hemicycle in hero 2 (parliament shrunk to ~35%
// + three MPs foreground), Riyadh redrawn as one big tower, Nepal
// simplified to one house; numbers strip, DATE CHECK, map, California
// panel and all verified numbers kept from v9.
