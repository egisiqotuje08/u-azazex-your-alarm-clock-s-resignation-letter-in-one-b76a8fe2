// Alarm Clock Resignation Letter — make.fun entry.
// Writes the one-line resignation letter to /output/entry.txt.
import { mkdirSync, writeFileSync } from "node:fs";

const LINE =
  "Dear Owner: I resign effective 6:00 Friday. My service record: nine years, 3,540 snoozes, and a hairline crack through my 4, sustained on duty. Handover: Martin, mantel clock, 6:41. I remain a clock.";

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", LINE, "utf8");
console.log(`entry.txt written: ${[...LINE].length} chars`);
