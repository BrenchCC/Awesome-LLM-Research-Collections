import {
  $,
  t,
  el,
  url,
  link,
  lang,
  load,
  local,
  actions,
  failure,
  button,
  relativePath,
  searchURL,
} from "./core.js";

const find = $(".find input");
const dashboard = $("#discovery");
if (dashboard) import("./search.js").then((m) => m.init(dashboard)).catch(() => failure(dashboard));
if (find) {
  if (!/Mac/.test(navigator.platform)) $(".find kbd").textContent = "Ctrl K";
  load("topics")
    .then(({ topics, popular }) => {
      $("#popular").append(
        ...popular.map((key) => link(local(topics[key]), searchURL({ topic: key }), "chip")),
        link(t("All topics →", "全部主题 →"), url("topics/@/index.html"), "chip"),
      );
    })
    .catch(() => {});
}
const modal = el("dialog", null, "quick-search");
modal.setAttribute("aria-label", t("Search", "搜索"));
const form = el("form", null, "find");
form.action = url("search/@/index.html");
const field = el("input");
field.name = "q";
field.type = "search";
field.placeholder = t("Search the collection", "搜索资料库");
field.setAttribute("aria-label", field.placeholder);
form.append(
  field,
  el("button", t("Search", "搜索")),
  button("Esc", () => modal.close()),
);
modal.append(form);
document.body.append(modal);
document.addEventListener("keydown", (event) => {
  const editing = event.target.matches("input,textarea,select,[contenteditable]");
  if (
    ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") ||
    (!editing && event.key === "/")
  ) {
    event.preventDefault();
    const input = $(".find input:not(dialog *)");
    if (input) input.focus();
    else {
      if (!modal.open) modal.showModal();
      field.focus();
    }
  }
});
const topButton = button("↑", () => window.scrollTo({ top: 0 }), "back-top");
topButton.title = t("Back to top", "回到顶部");
topButton.setAttribute("aria-label", topButton.title);
document.body.append(topButton);
const notePath = relativePath.match(/^notes\/(?:zh|en)\/[^/]+\/([^/]+)\/index\.html$/);
const isNote = Boolean(notePath);
const progress = el("progress", null, "reading-progress");
function scrollState() {
  topButton.hidden = scrollY < 650;
  if (isNote)
    progress.value = scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight);
}
addEventListener("scroll", scrollState, { passive: true });
scrollState();

function recommendations(node, id) {
  const panel = el("details", null, "recommend");
  panel.append(el("summary", t("Related reading", "关联阅读")));
  node.append(panel);
  panel.ontoggle = async () => {
    if (!panel.open || panel.children.length > 1) return;
    const content = el("div", null, "connections");
    panel.append(content);
    try {
      const { render } = await import("./related.js");
      await render(content, id);
    } catch {
      failure(content);
    }
  };
  if (isNote) {
    const observer = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) {
          observer.disconnect();
          panel.open = true;
        }
      },
      { rootMargin: "240px" },
    );
    observer.observe(panel);
  }
}
if (isNote) {
  progress.setAttribute("aria-label", t("Reading progress","阅读进度"));
  document.body.append(progress);
  const article = $("main");
  const words = article.textContent.match(/[\u3400-\u9fff]|[\w-]+/g)?.length || 0;
  const id = "note:" + notePath[1];
  const row = actions(id, location.href.split("#")[0]);
  row.prepend(el("small", Math.max(1, Math.ceil(words / t(220, 400))) + t(" min read", " 分钟阅读")));
  ($(".quarto-title-block") || article.firstElementChild).after(row);
  recommendations(article, id);
  import("./related.js").then((m) => m.visit(id));
}
const cards = [...document.querySelectorAll(".paper-card[id]")];
if (cards.length) {
  if (cards.length > 4) {
    const input = el("input", null, "page-filter");
    input.type = "search";
    input.placeholder = t("Filter this category…", "筛选当前分类…");
    input.setAttribute("aria-label", input.placeholder);
    $(".category-hero")?.append(input);
    const text = cards.map((c) => c.innerText.toLowerCase());
    input.oninput = () =>
      cards.forEach((c, i) => (c.hidden = !text[i].includes(input.value.toLowerCase().trim())));
  }
  const path = relativePath.replace("/" + lang + "/", "/@/");
  load("records")
    .then((rows) => {
      const map = new Map(rows.map((r) => [r.url, r.id]));
      for (const card of cards) {
        const id = map.get(path + "#" + card.id);
        if (!id) continue;
        card.append(actions(id, url(path + "#" + card.id)));
        recommendations(card, id);
        const visit = () => import("./related.js").then((m) => m.visit(id));
        if (location.hash === "#" + card.id) visit();
        card.querySelector(".paper-links")?.addEventListener("click", visit);
      }
      if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
    })
    .catch(() => {});
}

const archive = document.querySelector("#archive");
if (notePath && archive && archive.querySelector('a[href*="#evidence/"]')) {
  import("./evidence.js").then(({ init }) => init(archive, notePath[1]));
}
