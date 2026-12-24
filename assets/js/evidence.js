import { button, el, link, t, url } from "./core.js";

const prefix = "#evidence/";
const labels = {
  Issue: "Issue", PR: "PR",
  md: t("Documents", "文档"), jsonl: t("Data rows", "数据记录"),
  config: t("Configuration", "配置"), code: t("Scripts", "脚本"),
  diff: t("Diff", "版本差异"), other: t("Other", "其他")
};

function entries(files) {
  const rows = [];
  const items = new Map(files["07-evidence/items.jsonl"].trim().split("\n").map(line => {
    const item = JSON.parse(line);
    return [item.n, item];
  }));
  for (const [path, text] of Object.entries(files)) {
    const number = path.match(/records\/(\d+)\.md$/);
    const item = number && items.get(Number(number[1]));
    const ext = path.split(".").pop();
    const group = path.includes("/") ? path.split("/")[0] : "/";
    function add(key, title, body, kind, date, state) {
      rows.push({ key, title, body, kind, group, date: date?.slice(0, 10), state,
        search: (key + " " + title + " " + body).toLowerCase() });
    }
    if (ext === "jsonl") {
      text.trimEnd().split("\n").forEach((line, i) => {
        const r = JSON.parse(line);
        const name = path.split("/").pop().split(".")[0];
        const id = r.n ? "#" + r.n : r.id || r.hash?.slice(0, 8);
        add(path + ":" + (i + 1), [name, id, r.event || r.type || r.title || r.subject || r.name].join(" "),
          line, "jsonl", r.time, r.result || r.state);
      });
    } else {
      const kind = item?.kind || ({ md: "md", yml: "config", json: "config", sh: "code", mjs: "code", diff: "diff" })[ext] || "other";
      const date = item?.time || path.match(/\d{4}-\d\d-\d\d/)?.[0];
      add(path, text.match(/^# (.+)/)?.[1] || path, text, kind, date, item?.merged ? "merged" : item?.state);
    }
  }
  return rows;
}

// Treat every archived string as data. Never mount supplied HTML or execute scripts.
function documentView(row, files) {
  const view = el("div", null, "evidence-text");
  if (!row.key.endsWith(".md")) {
    const json = row.kind === "jsonl" || row.key.endsWith(".json");
    view.append(el("pre", json ? JSON.stringify(JSON.parse(row.body), null, 2) : row.body));
    return view;
  }
  function inline(node, text) {
    for (const part of text.split(/(\[[^\]]+\]\([^\s)]+\)|`[^`]+`|\*\*[^*]+\*\*)/g)) {
      const m = part.match(/^\[([^\]]+)\]\(([^)]+)\)$/);
      if (m && /^https?:\/\//i.test(m[2])) {
        const a = link(m[1], m[2]);
        a.target = "_blank";
        a.rel = "noopener noreferrer";
        node.append(a);
      } else if (m) {
        const path = new URL(m[2], "https://archive.invalid/" + row.key).pathname.slice(1);
        node.append(Object.hasOwn(files, path) ? link(m[1], prefix + path) : part);
      } else if (part.startsWith("**")) node.append(el("strong", part.slice(2, -2)));
      else if (part.startsWith("`")) node.append(el("code", part.slice(1, -1)));
      else node.append(part);
    }
  }
  let code, table;
  for (const line of row.body.split("\n")) {
    if (line.startsWith("```")) {
      code = code ? null : el("pre");
      if (code) view.append(code);
    } else if (code) code.append(line + "\n");
    else if (line.startsWith("|")) {
      if (/^\|[\s:|-]+$/.test(line)) continue;
      const cell = table ? "td" : "th";
      if (!table) {
        table = el("table");
        view.append(table);
      }
      const tr = table.insertRow();
      for (const value of line.replace(/^\||\|$/g, "").split("|")) {
        const td = el(cell);
        inline(td, value.trim());
        tr.append(td);
      }
    } else {
      table = null;
      if (!line.trim()) continue;
      const p = el(/^#+ /.test(line) ? "h4" : line.startsWith("> ") ? "blockquote" : "p");
      inline(p, line.replace(/^(#+ |> )/, "").replace(/^- /, "• "));
      view.append(p);
    }
  }
  return view;
}

function browser(host, files) {
  const rows = entries(files);
  const byKey = new Map(rows.map(r => [r.key, r]));
  const controls = el("div", null, "evidence-controls");
  const query = el("input");
  query.type = "search";
  query.placeholder = t("Search text, #240, SHA…", "搜索全文、#240、提交哈希…");
  query.setAttribute("aria-label", query.placeholder);
  controls.append(query);
  function select(label, values) {
    const field = el("select");
    field.setAttribute("aria-label", label);
    field.add(new Option(label, ""));
    for (const value of values) field.add(new Option(labels[value] || value, value));
    controls.append(field);
    return field;
  }
  const group = select(t("All folders", "全部目录"), new Set(rows.map(r => r.group)));
  const kind = select(t("All types", "全部类型"), Object.keys(labels));
  const date = select(t("Date (UTC)", "日期 (UTC)"), [...new Set(rows.map(r => r.date).filter(Boolean))].sort());
  const state = select(t("Latest state", "采集时状态"), new Set(rows.map(r => r.state).filter(Boolean)));
  const list = el("div", null, "evidence-list");
  const reader = el("div", null, "evidence-reader");
  const layout = el("div", null, "evidence-layout");
  const count = el("output");
  const summary = el("div", null, "evidence-summary");
  let selected, matches, page = 0, raw = false;
  function renderList() {
    list.replaceChildren();
    count.textContent = t("Matches ", "匹配 ") + matches.length.toLocaleString();
    if (!matches.length) list.append(el("p", t("No matches. Clear filters to retry.", "无匹配结果，请清除筛选。")));
    for (const r of matches.slice(page, page + 40)) {
      const a = link(r.title, prefix + r.key);
      a.prepend(el("small", [labels[r.kind], r.date, r.state].filter(Boolean).join(" · ")));
      if (r === selected) a.setAttribute("aria-current", "true");
      list.append(a);
    }
    if (page > 0) list.prepend(button(t("Previous", "上一页"), () => { page -= 40; renderList(); }));
    if (page + 40 < matches.length) list.append(button(t("Next", "下一页"), () => { page += 40; renderList(); }));
    list.scrollTop = 0;
  }
  function filter() {
    const term = query.value.trim().toLowerCase();
    matches = rows.filter(r => (!group.value || r.group === group.value) && (!kind.value || r.kind === kind.value) &&
      (!date.value || r.date === date.value) && (!state.value || r.state === state.value) && r.search.includes(term));
    if (/^#\d+$/.test(term)) matches.sort((a,b) => Number(b.title.includes(" " + term + " ·")) - Number(a.title.includes(" " + term + " ·")));
    page = 0;
    renderList();
  }
  controls.oninput = filter;
  const clear = button(t("Reset", "清除筛选"), () => {
    for (const field of controls.children) field.value = "";
    filter();
  });
  const toggle = button("", () => { raw = !raw; show(); });
  const copy = button(t("Copy link", "复制链接"), async () => {
    const href = new URL(prefix + selected.key, location.href).href;
    try {
      await navigator.clipboard.writeText(href);
      copy.textContent = t("Copied", "已复制");
    } catch { window.prompt(t("Copy this link", "复制此链接"), href); }
  });
  function show() {
    toggle.textContent = raw ? t("Preview", "阅读") : t("Source", "原文");
    copy.textContent = t("Copy link", "复制链接");
    const bar = el("div", null, "evidence-summary");
    bar.append(el("small", selected.key), toggle, copy);
    const content = raw ? el("pre", selected.body) : documentView(selected, files);
    reader.replaceChildren(bar, content);
    reader.scrollTop = 0;
  }
  summary.append(count, clear);
  layout.append(list, reader);
  host.replaceChildren(controls, summary, layout);
  filter();
  return key => {
    if (files[key] && key.endsWith(".jsonl")) {
      clear.click();
      query.value = key + ":";
      filter();
      key += ":1";
    }
    selected = byKey.get(key);
    if (!selected) {
      renderList();
      reader.replaceChildren(el("p", t("Unknown record", "未找到该记录")));
      return;
    }
    for (const a of document.querySelectorAll(".language-toggle-option")) a.hash = location.hash;
    if (!matches.includes(selected)) clear.click();
    const index = matches.indexOf(selected);
    page = index - index % 40;
    renderList();
    const active = list.querySelector("[aria-current]");
    if (active) list.scrollTop = active.offsetTop - list.offsetTop;
    raw = false;
    show();
  };
}

export function init(section, slug) {
  // Quarto can mark fragment links as external on preview origins.
  for (const a of section.closest("main").querySelectorAll('a[href*="#evidence/"]')) {
    if (a.origin !== location.origin || a.pathname !== location.pathname) continue;
    a.setAttribute("href", a.hash);
    a.removeAttribute("target");
    a.classList.remove("external");
  }
  const host = el("div", null, "evidence");
  section.append(host);
  let ready;
  async function navigate() {
    if (!location.hash.startsWith(prefix)) return;

    if (!ready) {
      host.textContent = t("Loading archive…", "正在加载资料库…");
      ready = fetch(url("notes/assets/" + slug + "/evidence/snapshot.json"))
        .then(response => {
          if (!response.ok) throw Error(response.status);
          return response.json();
        }).then(files => browser(host, files));
    }
    try {
      const open = await ready;
      if (location.hash.startsWith(prefix)) {
        open(location.hash.slice(prefix.length));
        host.scrollIntoView({ block: "start", behavior: "instant" });
      }
    } catch {
      ready = null;
      host.replaceChildren(button(t("Load failed. Retry", "加载失败，点击重试"), navigate));
    }
  }
  window.addEventListener("hashchange", navigate);
  section.closest("main").addEventListener("click", event => {
    if (event.target.closest("a")?.getAttribute("href") === location.hash) navigate();
  });
  navigate();
}
