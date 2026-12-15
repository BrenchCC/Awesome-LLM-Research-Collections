import {
  t,
  url,
  link,
  el,
  load,
  local,
  lang,
  label,
  actions,
  button,
  toggle,
  read,
  save,
  searchURL,
  relativePath,
} from "./core.js";
import { prepare, rank, bodyIndex } from "./rank.js";

const types = ["paper", "note", "blog"];
const newest = (a, b) => b.date.localeCompare(a.date);
function explore(root, rows, { domains, topics, categories }) {
  const stats = el("div", null, "chips");
  for (const kind of types)
    stats.append(
      link(
        rows.filter((r) => r.type === kind).length + " " + label(kind),
        searchURL({ type: kind }),
        "chip",
      ),
    );
  stats.append(link("RSS ↗", url("assets/discovery/" + lang + ".xml"), "chip"));
  root.replaceChildren(stats);
  const groups = el("div", null, "category-grid");
  for (const [key, domain] of Object.entries(domains)) {
    const members = rows.filter((r) => domain[2].includes(r.category));
    const card = link("", searchURL({ domain: key }), "category-card");
    card.append(
      el("small", members.length + t(" resources", " 条资料")),
      el("h3", local(domain)),
      el("p", [...new Set(members.map((r) => local(categories[r.category] || r.subcategory)))].join(" · ")),
    );
    groups.append(card);
  }
  root.append(groups, el("h2", t("Topics", "技术主题")));
  const grid = el("div", null, "category-grid");
  for (const [key, names] of Object.entries(topics)) {
    const members = rows.filter((r) => r.topics.includes(key)).sort(newest);
    if (!members.length) continue;
    const panel = el("article", null, "topic-card");
    panel.id = key;
    const heading = el("h3");
    heading.append(link(local(names), searchURL({ topic: key })));
    panel.append(
      heading,
      el(
        "small",
        names[Number(lang === "en")] +
          " · " +
          types.map((k) => label(k) + " " + members.filter((r) => r.type === k).length).join(" / "),
      ),
    );
    const representative = [...members].sort((a, b) => b.citedBy.length - a.citedBy.length)[0];
    panel.append(
      el(
        "p",
        t("Representative abstract · ", "代表条目摘要 · ") + local(representative.description),
        "excerpt",
      ),
      link(t("Featured · ", "代表 · ") + local(representative.title), url(representative.url)),
    );
    if (members[0] !== representative)
      panel.append(link(t("Latest · ", "最新 · ") + local(members[0].title), url(members[0].url)));
    const adjacent = new Map();
    for (const r of members)
      for (const id of r.topics) if (id !== key) adjacent.set(id, (adjacent.get(id) || 0) + 1);
    const chips = el("div", null, "chips");
    for (const [other] of [...adjacent].sort((a, b) => b[1] - a[1]).slice(0, 2))
      chips.append(link(local(topics[other]), "#" + other, "chip"));
    chips.append(toggle("topics", key, t("+ Follow", "关注"), t("Following", "已关注")));
    panel.append(chips);
    grid.append(panel);
  }
  root.append(grid);
  if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
}

function highlight(node, text, query) {
  const at = query ? text.toLowerCase().indexOf(query.toLowerCase()) : -1;
  if (at < 0) node.textContent = text;
  else
    node.append(
      text.slice(0, at),
      el("mark", text.slice(at, at + query.length)),
      text.slice(at + query.length),
    );
}
function library(root, rows, topics) {
  const keys = ["saved", "later", "topics"];
  const file = el("input");
  file.type = "file";
  file.accept = ".json";
  file.hidden = true;
  file.onchange = async () => {
    try {
      const data = JSON.parse(await file.files[0].text());
      for (const key of keys) {
        const valid = new Set(key === "topics" ? Object.keys(topics) : rows.map((r) => r.id));
        if (!Array.isArray(data[key]) || data[key].some((id) => !valid.has(id))) throw Error();
      }
      for (const key of keys) save(key, [...new Set([...read(key), ...data[key]])]);
      location.reload();
    } catch {
      alert(t("Invalid collection", "无法导入该收藏文件"));
    }
  };
  root.append(
    file,
    button(t("Import", "导入收藏"), () => file.click()),
    button(t("Export", "导出收藏"), () => {
      const data = Object.fromEntries(keys.map((k) => [k, read(k)]));
      const a = link(
        "",
        "data:application/json;charset=utf-8," + encodeURIComponent(JSON.stringify(data)),
      );
      a.download = "research.json";
      a.click();
    }),
    button(t("Clear history", "清除历史"), () => {
      if (confirm(t("Clear local reading history?", "清除本机阅读历史？"))) {
        save("history", []);
        location.reload();
      }
    }),
  );
}

export async function init(root) {
  const [rows, config] = await Promise.all([load("records"), load("topics")]);
  if (relativePath.startsWith("topics/")) return explore(root, rows, config);
  const { topics, domains } = config;
  const index = prepare(rows);
  const params = new URLSearchParams(location.search);
  const form = el("form", null, "find");
  const input = el("input");
  input.type = "search";
  input.name = "q";
  input.placeholder = t("Title, topic or arXiv ID", "论文名、技术主题或 arXiv ID");
  input.setAttribute("aria-label", input.placeholder);
  input.value = params.get("q") || "";
  form.append(input, el("button", t("Search", "搜索")));
  const layout = el("div", null, "results-layout");
  const side = el("details", null, "filters");
  side.open = innerWidth >= 760;
  side.append(el("summary", t("Filters", "筛选")));
  const results = el("div");
  const status = el("p", null, "result-count");
  status.setAttribute("role", "status");
  const list = el("div");
  results.append(status, list);
  root.replaceChildren(form, layout);
  layout.append(side, results);
  const choices = {};
  const options = (obj) => Object.entries(obj).map(([k, v]) => [k, local(v)]);
  const distinct = (key) => [...new Set(rows.map(key))].sort().map((v) => [v, v]);
  for (const [key, name, values] of [
    ["type", t("Content", "资料类型"), types.map((k) => [k, label(k)])],
    ["domain", t("Field", "研究领域"), options(domains)],
    ["topic", t("Topic", "技术主题"), options(topics)],
    ["category", t("Category", "原始分类"), options(config.categories)],
    ["year", t("Year", "年份"), distinct((r) => r.date.slice(0, 4)).reverse()],
    [
      "resource",
      t("Resource", "资源"),
      [
        ["code", t("Code", "代码")],
        ["hugging_face", "Hugging Face"],
        ["project", t("Project", "项目")],
      ],
    ],
    [
      "library",
      t("My library", "我的资料"),
      [
        ["saved", t("Saved", "收藏")],
        ["later", t("Read later", "稍后读")],
        ["history", t("History", "历史")],
        ["topics", t("Following", "关注主题")],
      ],
    ],
    [
      "sort",
      t("Order", "排序"),
      [
        ["new", t("Newest", "最新")],
        ["old", t("Oldest", "最早")],
      ],
    ],
  ]) {
    const wrapper = el("label", name);
    const select = el("select");
    choices[key] = select;
    select.add(new Option(key === "sort" ? t("Relevance", "相关度") : t("All", "全部"), ""));
    for (const [value, title] of values) select.add(new Option(title, value));
    select.value = params.get(key) || "";
    if (select.selectedIndex < 0) select.selectedIndex = 0;
    select.onchange = () => update(1);
    wrapper.append(select);
    side.append(wrapper);
  }
  side.append(link(t("Reset", "清空条件"), searchURL({})));
  const tools = el("div", null, "chips");
  library(tools, rows, topics);
  side.append(tools);

  let revision = 0,
    timer,
    prose;
  async function update(page, replace = false, initial = false) {
    const token = ++revision;
    const query = input.value
      .replace(/(?:^|\s)(type|year):(\S+)/gi, (match, k, v) => {
        const choice = choices[k.toLowerCase()];
        if (![...choice.options].some((o) => o.value === v)) return match;
        choice.value = v;
        return " ";
      })
      .trim();
    if (query !== input.value.trim()) input.value = query;
    const filters = Object.fromEntries(
      Object.entries(choices)
        .map(([k, s]) => [k, s.value])
        .filter(([, v]) => v),
    );
    let body = new Map(),
      graph = {};
    if (query) {
      const exactId = /^\d{4}\.\d{4,5}$/.test(query);
      const [raw, edges] = await Promise.all([
        exactId || prose ? {} : load("body").catch(() => ({})),
        load("related").catch(() => ({}))
      ]);
      if (!prose && Object.keys(raw).length) prose = bodyIndex(raw, Number(lang === "zh"));
      if (!exactId && prose) body = prose(query);
      graph = edges;
      if (token !== revision) return;
    }
    const scores = rank(index, query, topics, body, graph);
    const ids = filters.library ? read(filters.library) : [];
    const hits = rows.filter(
      (r) =>
        scores.has(r.id) &&
        (!filters.type || r.type === filters.type) &&
        (!filters.category || filters.category === r.category) &&
        (!filters.year || r.date.startsWith(filters.year)) &&
        (!filters.resource || r.resources[filters.resource]) &&
        (!filters.domain || domains[filters.domain][2].includes(r.category)) &&
        (!filters.topic || r.topics.includes(filters.topic)) &&
        (!filters.library ||
          (filters.library === "topics" ? r.topics.some((k) => ids.includes(k)) : ids.includes(r.id))),
    );
    hits.sort((a, b) =>
      filters.sort === "old"
        ? -newest(a, b)
        : filters.sort === "new"
          ? newest(a, b)
          : filters.library === "history"
            ? ids.indexOf(a.id) - ids.indexOf(b.id)
            : scores.get(b.id).score - scores.get(a.id).score || newest(a, b),
    );
    const pages = Math.max(1, Math.ceil(hits.length / 20));
    page = Math.min(pages, Math.max(1, Math.floor(page) || 1));
    if (query) filters.q = query;
    if (page > 1) filters.page = page;
    if (!initial) history[replace ? "replaceState" : "pushState"]({}, "", searchURL(filters));
    document.querySelectorAll("[data-language-target]").forEach((a) => {
      a.search = location.search;
    });
    status.textContent = hits.length + t(" results", " 条结果") + " · " + page + " / " + pages;
    list.replaceChildren();
    if (!hits.length)
      list.append(
        el("p", t("Try a shorter term or reset filters.", "试试更短的关键词，或清空筛选条件。")),
        link(t("Explore topics", "查看主题"), url("topics/@/index.html")),
      );
    for (const r of hits.slice((page - 1) * 20, page * 20)) {
      const match = scores.get(r.id);
      const card = el("article", null, "hit");
      const heading = link("", url(r.url), "hit-title");
      highlight(heading, local(r.title), query);
      const description = el("p");
      highlight(description, match.snippet || local(r.description), query);
      const meta = [label(r.type), r.date, local(r.subcategory)];
      if (match.score === 10) meta.push(t("Similar", "语义扩展"));
      if (match.score === 40) meta.push(t("Cites match", "引用匹配"));
      card.append(el("small", meta.join(" · ")), heading, description);
      const row = actions(r.id, heading.href);
      for (const [k, href] of Object.entries(r.resources)) {
        if (!/^https?:\/\//i.test(href)) continue;
        const a = link(
          {
            paper: t("Paper", "论文"),
            code: t("Code", "代码"),
            hugging_face: "HF",
            project: t("Project", "项目"),
            blog: t("Blog", "博客"),
          }[k] + " ↗",
          href,
          "chip",
        );
        a.target = "_blank";
        a.rel = "noopener";
        row.append(a);
      }
      card.append(row);
      list.append(card);
    }
    const nav = el("nav", null, "chips");
    for (const [dest, text] of [
      [page - 1, t("← Previous", "← 上一页")],
      [page + 1, t("Next →", "下一页 →")],
    ]) {
      if (dest > 0 && dest <= pages)
        nav.append(
          button(text, () => {
            update(dest);
            form.scrollIntoView();
          }),
        );
    }
    list.append(nav);
  }
  input.oninput = () => {
    clearTimeout(timer);
    timer = setTimeout(() => update(1, true), 150);
  };
  form.onsubmit = (e) => {
    e.preventDefault();
    clearTimeout(timer);
    update(1, true);
  };
  root.onkeydown = (event) => {
    if (!["ArrowDown", "ArrowUp"].includes(event.key) || event.target.matches("select")) return;
    const links = [input, ...list.querySelectorAll(".hit-title")];
    const i = links.indexOf(event.target);
    if (i < 0) return;
    event.preventDefault();
    links[(i + (event.key === "ArrowDown" ? 1 : -1) + links.length) % links.length].focus();
  };
  addEventListener("popstate", () => {
    const current = new URLSearchParams(location.search);
    input.value = current.get("q") || "";
    for (const [k, choice] of Object.entries(choices)) choice.value = current.get(k) || "";
    update(Number(current.get("page")), true, true);
  });
  await update(Number(params.get("page")), true, true);
}
