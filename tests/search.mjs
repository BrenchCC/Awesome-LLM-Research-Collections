import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { prepare, rank, bodyIndex } from "../assets/js/rank.js";

const read = (name) => JSON.parse(readFileSync("assets/discovery/" + name + ".json"));
const rows = read("records"),
  { topics } = read("topics"),
  edges = read("related");
const index = prepare(rows),
  body = bodyIndex(read("body"), 1);
const cases = [
  ["DeepSeek V4", "paper:2606.19348"],
  ["长上下文", "note:deepseek-v4-hybrid-attention"],
  ["组相对策略优化", "note:grpo-loss-analysis"],
  ["agent memory", "paper:2610.34073"],
  ["GRPO", "note:grpo-loss-analysis"],
  ["混合专家", "paper:2405.04434"],
  ["KV缓存", "paper:2611.03142"],
  ["agentic RL", "note:agentic-rl-trajectory-data-contract"],
  ["sparse attention", "paper:2606.09079"],
  ["蒸馏", "note:opd-local-credit-global-correctness"],
  ["多智能体", "paper:2605.30611"],
  ["强化学习", "note:policy-lag-and-advantage-collapse"],
  ["OPD", "note:opd-local-credit-global-correctness"],
  ["RSI", "paper:2611.36706"],
  ["SkillRL", "note:skillrl-failure-to-reusable-skill"],
  ["DINO", "note:dino-series"],
  ["Kimi Linear", "note:kimi-linear-kda"],
  ["视觉语言", "paper:2610.36671"],
  ["qwen3 vl", "note:From-Qwen-VL-to-Qwen3-VL"],
  ["entropy collapse", "note:Entropy_Collapse"],
  ["Agent skills", "paper:2605.18401"],
  ["KV cache", "paper:2611.03142"],
  ["Tool use", "paper:2610.33568"],
  ["reward modeling", "paper:2604.10072"],
  ["recursive self-improvement", "note:recursive-self-improvement"],
  ["coding agents", "note:self-evolving-coding-agents"],
  ["hybrid attention", "note:deepseek-v4-hybrid-attention"],
  ["mixture of experts", "paper:2405.04434"],
  ["group relative policy optimization", "note:grpo-loss-analysis"],
  ["检索", "note:query-understanding-and-rewriting"],
  ["Agentic Search", "paper:2605.15184"],
  ["DPO", "note:dpo-with-sft-loss"],
  ["policy lag", "note:policy-lag-and-advantage-collapse"],
  ["DeepSeek-V4", "paper:2606.19348"],
  ["kimi-linear", "note:kimi-linear-kda"],
  ["SkillRL", "paper:2602.08234"],
  ["Kimi K3", "note:kimi-k3-open-frontier-intelligence"],
  ["KDA", "note:kimi-linear-kda"],
  ["稀疏注意力", "paper:2606.09079"],
  ["递归自我改进", "note:recursive-self-improvement"],
];
const timings = [];
let passed = 0;
for (const [query, expected] of cases) {
  const start = performance.now();
  const scores = rank(index, query, topics, body(query), edges);
  const hits = rows
    .filter((r) => scores.has(r.id))
    .sort((a, b) => scores.get(b.id).score - scores.get(a.id).score || b.date.localeCompare(a.date))
    .slice(0, 5);
  timings.push(performance.now() - start);
  if (hits.some((r) => r.id === expected)) passed++;
  else console.warn("Missing from top five", query, expected);
}
console.log("Top 5", passed, "/", cases.length, "p95 ms", timings.sort((a, b) => a - b)[37].toFixed(2));
assert.ok(passed / cases.length >= 0.9);
assert.equal(rank(index, "no-such-paper-405991377", topics).size, 0);
assert.ok(body("Lightning Indexer").has("note:deepseek-v4-hybrid-attention"));
for (const row of rows) {
  const ids = edges[row.id].flat();
  assert.ok(ids.length <= 6 && new Set(ids).size === ids.length);
  assert.ok(ids.every((id) => id !== row.id && edges[id]));
  const queries = new Set(row.title);
  if (/^paper:\d{4}\./.test(row.id)) queries.add(row.id.slice(6));
  for (const q of queries) {
    const scores = rank(index, q, topics);
    assert.equal(scores.get(row.id).score, 100);
    // A paper and its reading note can intentionally share a title.
    for (const [id, value] of scores) {
      if (value.score === 100 && id !== row.id)
        assert.ok(rows.find((r) => r.id === id).title.includes(q), q);
    }
  }
}
