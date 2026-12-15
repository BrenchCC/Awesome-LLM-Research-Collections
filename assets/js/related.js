import { t, el, load, url, local, link, label, read, save, button, searchURL } from "./core.js";

export function visit(id) {
  save("history", [id, ...read("history").filter((k) => k !== id)].slice(0, 100));
}
export async function render(container, id) {
  const [rows, graph, { topics }] = await Promise.all(["records", "related", "topics"].map(load));
  const items = new Map(rows.map((r) => [r.id, r]));
  const r = items.get(id);
  const [similar, lexical] = graph[id];
  for (const [text, ids] of [
    [t("Cited papers", "引用论文"), r.references],
    [t("Notes citing this", "引用此文的笔记"), r.citedBy],
    [t("Semantic neighbors", "语义相似"), similar],
    [t("Shared terms", "共同关键词"), lexical],
  ]) {
    if (!ids.length) continue;
    container.append(el("strong", text));
    for (const key of ids) {
      const row = items.get(key);
      container.append(link(label(row.type) + " · " + local(row.title), url(row.url)));
    }
  }
  const chips = el("div", null, "chips");
  for (const key of r.topics) chips.append(link(local(topics[key]), searchURL({ topic: key }), "chip"));
  container.append(chips);
  // A bounded, expandable two-hop map / 两层可展开关系图
  const first = [...r.citedBy, ...r.references, ...similar, ...lexical].slice(0, 5);
  if (!first.length) {
    container.append(
      link(t("More in this category →", "浏览同类资料 →"), searchURL({ category: r.category })),
    );
    return;
  }
  const tree = el("div", null, "tree");
  tree.hidden = true;
  container.append(
    button(t("Reading paths", "阅读路径"), () => (tree.hidden = !tree.hidden)),
    tree,
  );
  for (const key of first) {
    const next = items.get(key);
    const branch = el("details");
    branch.append(el("summary", local(next.title)), link(t("Open →", "打开 →"), url(next.url)));
    const second = [...next.references, ...next.citedBy, ...graph[key].flat()].filter((k) => k !== id);
    for (const sub of second.slice(0, 3))
      branch.append(link(local(items.get(sub).title), url(items.get(sub).url)));
    tree.append(branch);
  }
}
