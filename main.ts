// news-image-20261203 v5 — Thursday 3 December 2026: "The World in One Day".
//
// The picture is drawn locally by draw.py (Python 3 + PIL, fully
// deterministic) and committed to this repository as entry.png. This
// program does nothing but copy that committed file into the grader's
// output directory, so the two grader runs are byte-identical by
// construction: no network, no clock, no randomness, no deletion.
//
// Output directory: MAKEFUN_OUTPUT_DIR when the grader sets it, otherwise
// the absolute /output directory. (A relative fallback once broke the
// grader when its working directory was read-only, and a recursive wipe
// of the output dir once tried to delete the mount point itself — both
// are avoided here on purpose.)
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

if (!existsSync(source)) {
  console.error(`FATAL: committed entry.png not found at ${source}`);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });

const target = join(outDir, "entry.png");
copyFileSync(source, target);

const bytes = statSync(target).size;
console.log(`entry.png (${bytes} bytes) -> ${target}`);
// The gate refuses anything over 1 MiB, so fail loudly here instead of
// letting a too-big file reach the submission.
if (bytes > 1048576) {
  console.error("FATAL: entry.png exceeds the 1 MiB limit");
  process.exit(1);
}
console.log("OK: entry delivered, within size limit.");
