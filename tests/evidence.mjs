import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path/posix";

const slug = "qwen3dot8-rsi-oh-my-cli";
const resource = `assets/${slug}/evidence/snapshot.json`;
const files = JSON.parse(readFileSync("notes/" + resource, "utf8"));
const items = files["07-evidence/items.jsonl"].trim().split("\n").map(JSON.parse);
const manifest = JSON.parse(files["07-evidence/manifest.json"]);
assert.equal(Object.keys(files).length, 937);
assert.ok(files["02-prompts/LICENSE"]);
assert.equal(items.length, manifest.all.items);
const early = items.filter(item => item.time < manifest.cutExclusive);
assert.equal(early.filter(item => item.kind === "Issue").length, 151);
assert.equal(early.filter(item => item.kind === "PR").length, 127);
for (const item of items) {
  const path = "04-iterations/records/" + String(item.n).padStart(4, "0") + ".md";
  assert.ok(files[path].includes(item.url), path);
}
for (const [path, body] of Object.entries(files)) {
  if (path.endsWith(".jsonl")) body.trim().split("\n").forEach(line => JSON.parse(line));
  if (!path.endsWith(".md")) continue;
  for (const [, href] of body.matchAll(/\]\(([^)\s]+)\)/g)) {
    if (/^(https?:|#|mailto:)/.test(href)) continue;
    assert.ok(Object.hasOwn(files, join(dirname(path), href.split("#")[0])), path + " -> " + href);
  }
}
function citations(lang) {
  const article = readFileSync(`notes/${lang}/agents/${slug}/index.qmd`, "utf8");
  assert.ok(article.includes("  - ../../../" + resource));
  assert.ok(article.includes("{#archive}"));
  const paths = [...article.matchAll(/\]\(#evidence\/([^)]+)\)/g)].map(match => match[1]);
  assert.ok(paths.length > 0);
  for (const path of paths) assert.ok(Object.hasOwn(files, path), path);
  return paths;
}
assert.deepEqual(citations("en"), citations("zh"));
console.log("Verified snapshot, archive links and paired citations");
