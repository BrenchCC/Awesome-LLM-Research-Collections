export const norm = (s) =>
  s
    .normalize("NFKC")
    .toLowerCase()
    .replace(/[^\p{L}\p{N}]+/gu, " ")
    .trim();
const compact = (s) => norm(s).replaceAll(" ", "");
export function prepare(rows) {
  return rows.map((r) => ({
    r,
    titles: r.title.map(compact),
    tags: compact([...r.tags, ...r.subcategory, r.category].join(" ")),
    desc: compact(r.description.join(" ")),
  }));
}
function tokens(s) {
  return (s.match(/[a-z0-9]+|[\p{Script=Han}]+/gu) || []).flatMap((w) =>
    /^[a-z0-9]/.test(w) || w.length < 2
      ? [w]
      : Array.from({ length: w.length - 1 }, (_, i) => w.slice(i, i + 2)),
  );
}
export function bodyIndex(body, lang) {
  const postings = new Map(),
    sections = [];
  for (const [id, pair] of Object.entries(body)) {
    for (const section of [...pair[lang], ...pair[1 - lang]]) {
      const n = sections.push({ id, section }) - 1;
      for (const word of new Set(tokens(norm(section)))) {
        if (!postings.has(word)) postings.set(word, new Set());
        postings.get(word).add(n);
      }
    }
  }
  return (query) => {
    const hits = new Map();
    const sets = tokens(norm(query))
      .map((w) => postings.get(w))
      .sort((a, b) => a.size - b.size);
    if (!sets.length || sets.includes(undefined)) return hits;
    for (const n of sets[0]) {
      if (!sets.every((set) => set.has(n))) continue;
      const { id, section } = sections[n];
      if (hits.has(id)) continue;
      const at = Math.max(0, section.toLowerCase().indexOf(query.toLowerCase()));
      hits.set(id, section.slice(Math.max(0, at - 45), at + 135));
    }
    return hits;
  };
}
export function rank(index, text, topics, body = new Map(), graph = {}) {
  const q = compact(text);
  const terms = norm(text).split(" ");
  const aliases = Object.keys(topics).filter((k) => topics[k].some((a) => compact(a) === q));
  const scores = new Map();
  for (const { r, titles, tags, desc } of index) {
    let score = 0,
      snippet = "";
    if (!q) score = 1;
    else if (r.id.split(":")[1] === text.trim() || titles.includes(q)) score = 100;
    else if (titles.some((v) => v.includes(q))) score = 85;
    else if (
      r.topics.some(
        (k) => aliases.includes(k) && topics[k].some((a) => titles.some((v) => v.includes(compact(a)))),
      )
    )
      score = 80;
    else if (r.topics.some((k) => aliases.includes(k)) || tags.includes(q)) score = 70;
    else if (desc.includes(q)) score = 55;
    else if (terms.every((w) => [...titles, tags, desc].some((s) => s.includes(w)))) score = 45;
    else if (body.has(r.id)) {
      score = 30;
      snippet = body.get(r.id);
    }
    if (score) scores.set(r.id, { score, snippet });
  }
  const seeds = [...scores]
    .filter(([, v]) => v.score >= 70)
    .sort((a, b) => b[1].score - a[1].score)
    .slice(0, 3);
  for (const [id] of seeds) {
    const r = index.find((x) => x.r.id === id).r;
    for (const ref of r.citedBy) if (!scores.has(ref)) scores.set(ref, { score: 40 });
    for (const key of graph[id]?.[0]?.slice(0, 3) || [])
      if (!scores.has(key)) scores.set(key, { score: 10 });
  }
  return scores;
}
