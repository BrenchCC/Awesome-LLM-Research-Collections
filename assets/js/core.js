export const { rootUrl, relativePath, lang } = window.research;
export const zh = lang === "zh";
export const t = (en, cn) => (zh ? cn : en);
export const local = (pair) => pair[Number(zh)];
export const url = (path) => new URL(path.replace("@", lang), rootUrl).href;
export const searchURL = (filters) => url("search/@/index.html") + "?" + new URLSearchParams(filters);
export const label = (kind) =>
  ({ paper: t("Paper", "论文"), note: t("Note", "笔记"), blog: t("Blog", "博客") })[kind];
export const $ = (selector) => document.querySelector(selector);
export function el(tag, text, cls) {
  const node = document.createElement(tag);
  if (text != null) node.textContent = text;
  if (cls) node.className = cls;
  return node;
}
export function link(text, href, cls) {
  const a = el("a", text, cls);
  a.href = href;
  return a;
}
export function button(text, action, cls = "chip") {
  const b = el("button", text, cls);
  b.type = "button";
  b.onclick = action;
  return b;
}
const cache = new Map();
export function load(name) {
  if (!cache.has(name))
    cache.set(
      name,
      fetch(url("assets/discovery/" + name + ".json"))
        .then((r) => {
          if (!r.ok) throw Error(name);
          return r.json();
        })
        .catch((e) => {
          cache.delete(name);
          throw e;
        }),
    );
  return cache.get(name);
}
export const read = (key) => {
  try {
    return JSON.parse(localStorage.getItem("research." + key)) || [];
  } catch {
    return [];
  }
};
export function save(key, ids) {
  try {
    localStorage.setItem("research." + key, JSON.stringify(ids));
  } catch {
    return false;
  }
  return true;
}
export function toggle(key, id, off, on) {
  const b = button("", () => {
    const ids = read(key);
    if (save(key, ids.includes(id) ? ids.filter((i) => i !== id) : [id, ...ids])) update();
    else b.textContent = t("Storage unavailable", "存储不可用");
  });
  function update() {
    const active = read(key).includes(id);
    b.textContent = active ? on : off;
    b.setAttribute("aria-pressed", String(active));
  }
  update();
  return b;
}
export function actions(id, href) {
  const row = el("div", null, "chips");
  const copy = button(t("Copy link", "复制链接"), async () => {
    try {
      await navigator.clipboard.writeText(href);
      copy.textContent = t("Copied", "已复制");
      setTimeout(() => (copy.textContent = t("Copy link", "复制链接")), 1200);
    } catch {
      prompt(t("Copy this link", "复制此链接"), href);
    }
  });
  row.append(
    toggle("saved", id, t("Save", "收藏"), t("Saved", "已收藏")),
    toggle("later", id, t("Read later", "稍后读"), t("Queued", "已加入待读")),
    copy,
  );
  return row;
}
export function failure(node) {
  node.replaceChildren(
    el("p", t("Index unavailable. Reload or browse the catalog.", "索引暂不可用，请刷新或浏览目录。")),
    link(t("Papers", "论文"), url("papers/@/index.html")),
    " · ",
    link(t("Notes", "笔记"), url("notes/@/index.html")),
  );
}
