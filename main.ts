// news-image-20261128 entry (Node 22, standard library only).
// The image is entry.png beside this file; the program copies it to
// /output/entry.png (or $MAKEFUN_OUTPUT_DIR when set, for local runs).
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(OUT_DIR, "entry.png");

const buf = readFileSync(SRC);

// The gate's limits: a whole PNG of at most 1 MiB and 1024 by 1024 pixels.
// The 8-byte PNG signature, then the IHDR chunk; width and height are
// big-endian u32s at offsets 16 and 20 of the file.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (buf.length < 24 || !buf.subarray(0, 8).equals(PNG_SIGNATURE) || buf.readUInt32BE(12) !== 0x49484452) {
  throw new Error("entry.png is not a PNG file");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (buf.length > 1_048_576) {
  throw new Error(`entry.png is ${buf.length} bytes (max 1048576)`);
}
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height} (max 1024x1024)`);
}

copyFileSync(SRC, DEST);
console.log(`copied entry.png (${buf.length} bytes, ${width}x${height}) -> ${DEST}`);
