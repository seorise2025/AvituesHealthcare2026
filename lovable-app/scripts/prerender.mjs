// Writes every route as complete HTML into dist/, with its own title,
// description, canonical, robots and JSON-LD in the <head>. AI crawlers that
// do not run JavaScript (GPTBot, ClaudeBot, PerplexityBot) read these files.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const dist = path.join(root, "dist");
const SITE = "https://aviteushealthcare.co.uk";
const template = fs.readFileSync(path.join(dist, "index.html"), "utf8");
const meta = JSON.parse(fs.readFileSync(path.join(root, "src", "pageMeta.json"), "utf8"));
const { render } = await import(pathToFileURL(path.join(root, "dist-ssr", "entry-server.js")).href);

const esc = (s) => s.replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const setMeta = (html, attr, key, value) => {
  const re = new RegExp(`<meta ${attr}="${key}" content="[^"]*">`);
  const tag = `<meta ${attr}="${key}" content="${esc(value)}">`;
  return re.test(html) ? html.replace(re, tag) : html.replace("</head>", `${tag}\n</head>`);
};

let count = 0;
for (const [route, m] of Object.entries(meta)) {
  const isNotFound = route === "/404/";
  const url = SITE + (isNotFound ? "/" : route);
  let html = template
    .replace(/<title>[^<]*<\/title>/, `<title>${esc(m.title)}</title>`)
    .replace(/<link rel="canonical" href="[^"]*">/, `<link rel="canonical" href="${url}">`);
  html = setMeta(html, "name", "description", m.description);
  html = setMeta(html, "property", "og:title", m.title);
  html = setMeta(html, "property", "og:description", m.description);
  html = setMeta(html, "property", "og:url", url);
  html = setMeta(html, "name", "robots", m.noindex ? "noindex,follow" : "index,follow");
  const ld = (m.jsonLd || [])
    .map((d) => `<script type="application/ld+json" data-page="1">${JSON.stringify(d).replace(/</g, "\\u003c")}</script>`)
    .join("\n");
  html = html.replace("</head>", `${ld}\n</head>`);
  // data-route lets the browser check it is hydrating the page it asked for. Hosts that
  // answer unknown URLs with index.html would otherwise hydrate the wrong page.
  html = html.replace('<div id="root"></div>', `<div id="root" data-route="${isNotFound ? "404" : route}">${render(isNotFound ? "/this-page-does-not-exist/" : route)}</div>`);
  const out = isNotFound ? path.join(dist, "404.html") : path.join(dist, route, "index.html");
  fs.mkdirSync(path.dirname(out), { recursive: true });
  fs.writeFileSync(out, html);
  count++;
}
console.log(`pre-rendered ${count} pages into dist/`);
