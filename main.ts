import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";
import process from "node:process";

const BUNDLED_IMAGE = new URL("./entry.png", import.meta.url).pathname;
const MAX_IMAGE_BYTES = 1024 * 1024;

function publishEntryImage(): string {
  const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  const { size } = statSync(BUNDLED_IMAGE);
  if (size > MAX_IMAGE_BYTES) {
    throw new Error(`entry.png is ${size} bytes, over the 1 MiB limit`);
  }
  mkdirSync(outputDir, { recursive: true });
  const target = join(outputDir, "entry.png");
  copyFileSync(BUNDLED_IMAGE, target);
  return target;
}

console.log(`entry.png copied to ${publishEntryImage()}`);
