#!/usr/bin/env python3
"""Make the built website readable for search engines and link previews.

Runs in the site workflow after build_catalog.py, on the assembled public/
folder. The site's pages are drawn by site.js from catalog.json, so their
HTML alone holds no game text; this writes it in:

- one page per title at public/t/<id>/index.html, made from title.html, with
  the title's text (description, store page, history, credits, platforms) in
  the HTML itself, a proper <title>, meta description, canonical link, Open
  Graph and Twitter card tags, and JSON-LD; site.js then draws the live page
  over it as before (it removes the static text in header())
- the same kind of text, a list of every title with a link to its page, in
  the home page and the category pages, plus their meta and link-preview tags
- the text of History, Get av, Submit and Support, read back from headless
  Chrome (needs google-chrome, as posters.py does)
- sitemap.xml and robots.txt

Link previews use public/t/<id>/poster.png when tools/posters.sh made one,
else img/og.png.

  python3 tools/build_pages.py public
"""
import html
import json
import re
import subprocess
import sys
import tempfile
import threading
from collections import Counter
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SITE = "https://asciiverse.sh"
KIND_PAGE = {"game": "games.html", "adventure": "adventures.html", "mud": "muds.html",
             "program": "programs.html", "art": "art.html", "movie": "movies.html"}
KIND_NAME = {"game": "a terminal game", "adventure": "a text adventure", "mud": "a MUD",
             "program": "a terminal program", "art": "terminal art", "movie": "an ASCII movie"}
PAGES = {  # page: (kinds listed, <h1>, meta description)
    "index.html": (list(KIND_PAGE), "Asciiverse: a home for terminal games",
                   "Asciiverse is a free home for games and programs that live in the terminal: roguelikes, "
                   "text adventures, MUDs, arcade games, puzzles and demos, old and new, each with a preview "
                   "and installed with one command."),
    "games.html": (["game"], "Games on Asciiverse",
                   "Terminal games on Asciiverse: roguelikes, arcade games, puzzles, card and board games, "
                   "strategy and more, from 1970s classics to new releases, each with a preview you can watch."),
    "adventures.html": (["adventure"], "Text adventures on Asciiverse",
                        "Text adventures on Asciiverse: Zork, Colossal Cave and new interactive fiction, "
                        "played in your terminal with the interpreter built in."),
    "muds.html": (["mud"], "MUDs on Asciiverse",
                  "MUDs on Asciiverse: the multi-user dungeons still running online, some for decades, "
                  "ready to play from your terminal."),
    "programs.html": (["program"], "Programs on Asciiverse", "Terminal programs and toys on Asciiverse."),
    "art.html": (["art"], "Art and demos on Asciiverse",
                 "Art and demos on Asciiverse: screensavers, effects and demoscene in the terminal."),
    "movies.html": (["movie"], "Movies on Asciiverse", "ASCII movies and animations on Asciiverse."),
}
OTHER_PAGES = {
    "get-av.html": "Get av, the Asciiverse launcher: browse, install, update and play terminal games with one command on Linux, macOS and Windows.",
    "history.html": "A history of games in the terminal, from Colossal Cave and Rogue to today, with every era playable on Asciiverse.",
    "submit.html": "Submit your terminal game or program to the Asciiverse catalog.",
    "support.html": "Support Asciiverse and the people who make its games.",
}

e = html.escape


def inline(s):
    s = e(s, quote=True)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" rel="noopener">\1</a>', s)
    return s


def render_page(md):
    """site.js renderPage: ## and ### headings, paragraphs, lists, bold, italic, code, links."""
    out, para, lst = [], [], None

    def flush_para():
        nonlocal para
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []

    def flush_list():
        nonlocal lst
        if lst:
            out.append(f"<{lst[0]}>" + "".join("<li>" + inline(i) + "</li>" for i in lst[1]) + f"</{lst[0]}>")
            lst = None

    for raw in md.split("\n"):
        line = raw.rstrip()
        if not line.strip():
            flush_para(); flush_list(); continue
        m = re.match(r"^(###?) (.*)$", line)
        if m:
            flush_para(); flush_list()
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            continue
        m = re.match(r"^\s*([-*]|\d+\.) (.*)$", line)
        if m:
            flush_para()
            tag = "ol" if m.group(1)[0].isdigit() else "ul"
            if not lst or lst[0] != tag:
                flush_list(); lst = (tag, [])
            lst[1].append(m.group(2))
        elif lst and re.match(r"^\s+\S", raw):
            lst[1][-1] += " " + line.strip()
        else:
            flush_list(); para.append(line.strip())
    flush_para(); flush_list()
    return "\n".join(out)


def os_names(t):
    p = " ".join((t.get("platforms") or {}).keys())
    return [n for k, n in (("linux", "Linux"), ("apple", "macOS"), ("windows", "Windows")) if k in p]


def head_tags(title, desc, url, image, extra=""):
    return (f'<title>{e(title)}</title>\n'
            f'<meta name="description" content="{e(desc)}">\n'
            f'<link rel="canonical" href="{e(url)}">\n'
            f'<meta property="og:site_name" content="Asciiverse">\n'
            f'<meta property="og:type" content="website">\n'
            f'<meta property="og:title" content="{e(title)}">\n'
            f'<meta property="og:description" content="{e(desc)}">\n'
            f'<meta property="og:url" content="{e(url)}">\n'
            f'<meta property="og:image" content="{e(image)}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="twitter:title" content="{e(title)}">\n'
            f'<meta name="twitter:description" content="{e(desc)}">\n'
            f'<meta name="twitter:image" content="{e(image)}">\n' + extra)


def set_head(doc, tags):
    doc = re.sub(r"<title>.*?</title>\n?", "", doc, count=1, flags=re.S)
    return doc.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + tags, 1)


def set_app(doc, static):
    return doc.replace('<main id="app"></main>', f'<main id="app"><div class="static">{static}</div></main>', 1)


def title_list(titles, ordered=False):
    items = "".join(f'<li><a href="/t/{e(t["id"])}/">{e(t["title"])}</a>: {e(t.get("description", ""))}</li>'
                    for t in (titles if ordered else sorted(titles, key=lambda t: t["title"].lower())))
    return f"<ul>{items}</ul>"


def related(t, titles, n=12):
    """Titles like this one, best first: topics in common, the same genre
    counting double, the same kind breaking near ties (more for a MUD, whose
    topics are shared with half the games). Equal scores go round the
    alphabet from this title on, so every page is linked from others."""
    mine, order = set(t.get("topics") or []), sorted(titles, key=lambda x: x["title"].lower())
    at = next(i for i, x in enumerate(order) if x["id"] == t["id"])
    ranked = []
    for i, x in enumerate(order):
        if i == at or not x.get("cast_url"):
            continue
        score = (len(mine & set(x.get("topics") or [])) + (2 if x.get("genre") and x["genre"] == t.get("genre") else 0)
                 + ((3 if t["kind"] == "mud" else 0.5) if x["kind"] == t["kind"] else 0))
        ranked.append((-score, (i - at) % len(order), x))
    return [x for _, _, x in sorted(ranked, key=lambda r: r[:2])[:n]]


def all_related(titles):
    """{id: related titles} for the whole catalog. A title few others name is
    added to the lists of the three it is closest to, so none is a dead end."""
    near = {t["id"]: related(t, titles) for t in titles}
    named = Counter(x["id"] for xs in near.values() for x in xs)
    for t in titles:
        if named[t["id"]] < 3:
            for x in near[t["id"]][:3]:
                if t not in near[x["id"]]:
                    near[x["id"]].append(t)
    return near


def title_page(t, template, image, collections, titles, near):
    tid = t["id"]
    url = f"{SITE}/t/{tid}/"
    kind = t.get("kind", "game")
    name = f'{t["title"]}, {KIND_NAME.get(kind, "a terminal game")} | Asciiverse'
    desc = t.get("description", "")
    dev = t.get("developer") or {}
    oses = os_names(t)
    ld = {
        "@context": "https://schema.org",
        "@type": "VideoGame" if kind in ("game", "adventure", "mud") else "SoftwareApplication",
        "name": t["title"], "description": desc, "url": url, "image": image,
        "applicationCategory": "Game" if kind in ("game", "adventure", "mud") else "MultimediaApplication",
        "operatingSystem": ", ".join(oses) or "Linux",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }
    if dev.get("name"):
        ld["author"] = {"@type": "Person" if " " in dev["name"] and "team" not in dev["name"].lower() else "Organization",
                        "name": dev["name"], **({"url": dev["url"]} if dev.get("url") else {})}
    if t.get("genre"):
        ld["genre"] = t["genre"]
    if t.get("year") or t.get("since"):
        ld["dateCreated"] = str(t.get("year") or t["since"])
    if t.get("license"):
        ld["license"] = t["license"]
    if t.get("repo"):
        ld["codeRepository"] = f'https://github.com/{t["repo"]}'
    jsonld = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"
    doc = set_head(template, '<base href="/">\n' + head_tags(name, desc, url, image, jsonld))
    doc = doc.replace("<body>", f'<body data-id="{e(tid)}" data-related="{e(" ".join(x["id"] for x in near))}">', 1)

    page = KIND_PAGE.get(kind, "games.html")
    parts = [f'<p class="crumbs"><a href="/">Asciiverse</a> › <a href="/{page}">{e(kind)}s</a>'
             + (f' › {e(t["genre"])}' if t.get("genre") else "") + f' › {e(t["title"])}</p>',
             f'<h1>{e(t["title"])}</h1>', f'<p class="one">{e(desc)}</p>',
             f'<p>Install and play it with av: <code>av install {e(tid)}</code></p>']
    if kind == "mud":
        c = t["connect"]
        parts[-1] = f'<p>Open it from av, or connect from any terminal or MUD client: <code>telnet {e(c["host"])} {c["port"]}</code></p>'
    if t.get("page"):
        parts.append(f'<article class="page">{render_page(t["page"])}</article>')
    if t.get("provenance"):
        parts.append(f'<h2>Where it comes from</h2><p>{e(t["provenance"])}</p>')
    facts = []
    if dev.get("name"):
        facts.append(f'<li>Developer: {e(dev["name"])}</li>')
    up = t.get("upstream") or {}
    if up.get("name") and up["name"] != dev.get("name"):
        facts.append(f'<li>Original: {e(up["name"])}</li>')
    if t.get("edition") == "asciiverse":
        # our build of someone else's game, said quietly beside its maker
        facts.append('<li>Edition: Asciiverse edition</li>')
    if t.get("year"):
        facts.append(f'<li>First released: {e(str(t["year"]))}</li>')
    if t.get("since"):
        facts.append(f'<li>Online since: {e(str(t["since"]))}</li>')
    if t.get("theme"):
        facts.append(f'<li>Theme: {e(t["theme"])}</li>')
    if t.get("language"):
        facts.append(f'<li>Language: {e(t["language"])}</li>')
    if kind == "mud" and t["connect"].get("tls_port"):
        facts.append(f'<li>TLS port: {t["connect"]["tls_port"]}</li>')
    if t.get("website"):
        facts.append(f'<li>Website: <a href="{e(t["website"])}">{e(t["website"])}</a></li>')
    if t.get("genre"):
        facts.append(f'<li>Genre: {e(t["genre"])}</li>')
    if oses:
        facts.append(f'<li>Runs on: {e(", ".join(oses))}</li>')
    if t.get("license"):
        facts.append(f'<li>License: {e(t["license"])}</li>')
    if t.get("repo"):
        facts.append(f'<li>Source: <a href="https://github.com/{e(t["repo"])}">github.com/{e(t["repo"])}</a></li>')
    parts.append("<ul>" + "".join(facts) + "</ul>")
    coll = t.get("collection")
    if coll and coll in collections:
        others = [x for x in titles if x.get("collection") == coll and x["id"] != tid]
        parts.append(f'<h2>Also in {e(collections[coll].get("name", coll))}</h2>' + title_list(others))
    parts.append("<h2>More like this</h2>" + title_list(near, ordered=True))
    static = '<div class="wrap">' + "\n".join(parts) + "</div>"
    return set_app(doc, static)


class Plain(HTMLParser):
    """A drawn page's <main id="app"> as plain HTML: headings, paragraphs,
    lists, links and code; without the header, footer, players, buttons and
    everything else that only works as a live page."""
    KEEP = {"h1", "h2", "h3", "h4", "p", "ul", "ol", "li", "a", "code", "strong", "b", "em", "i"}
    BLOCK = {"h1", "h2", "h3", "h4", "p", "ul", "ol", "li"}
    INLINE = {"span", "small", "label", "br"}
    VOID = {"br", "img", "input", "hr", "meta", "link", "source", "wbr"}
    DROP = {"script", "style", "button", "svg", "video", "input", "canvas", "iframe", "pre"}
    DROP_CLASS = {"site-head", "foot", "term", "ap-wrapper", "ap-player", "static"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.stack, self.skip, self.on, self.loose = [], [], 0, False, False
        self.href, self.linked = None, False   # a link opens at its first text

    def close_link(self):
        if self.linked:
            self.out.append("</a> ")
            self.href, self.linked = None, False

    def close_loose(self):
        self.close_link()
        if self.loose:
            self.out.append("</p>")
            self.loose = False

    def open_loose(self):
        if not self.loose and not any(t in self.BLOCK - {"ul", "ol"} for t in self.stack):
            self.out.append("<p>")
            self.loose = True

    def start_text(self):
        self.open_loose()
        if self.href and not self.linked:
            self.out.append(f'<a href="{e(self.href)}">')
            self.linked = True

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if not self.on:
            self.on = tag == "main" and a.get("id") == "app"
            return
        if tag in self.VOID:
            if not self.skip:
                self.out.append(" ")
            return
        if self.skip or tag in self.DROP or self.DROP_CLASS & set((a.get("class") or "").split()):
            self.skip += 1
            return
        self.stack.append(tag)
        if tag in self.BLOCK or tag not in self.KEEP | self.INLINE:
            self.close_loose()
        if tag == "a":
            href = re.sub(r"^(?!https?:)/?([\w-]+)\.html", r"/\1", a.get("href") or "")
            self.href = "/" if href == "/index" else href
        elif tag in self.KEEP:
            if tag not in self.BLOCK:
                self.start_text()
            self.out.append(f"<{tag}>")
        else:
            self.out.append(" ")

    def handle_endtag(self, tag):
        if not self.on or tag in self.VOID:
            return
        if self.skip:
            self.skip -= 1
            return
        if not self.stack:
            self.on = False        # </main>
            self.close_loose()
            return
        self.stack.pop()
        if tag == "a":
            self.close_link()
            self.href = None
        elif tag in self.KEEP:
            if tag in self.BLOCK:
                self.close_link()
            self.out.append(f"</{tag}>")
        elif tag not in self.INLINE:
            self.close_loose()
        else:
            self.out.append(" ")

    def handle_data(self, data):
        if not self.on or self.skip:
            return
        if data.strip():
            self.start_text()
        self.out.append(e(data))

    def text(self):
        s = "".join(self.out)
        for _ in range(3):
            s = re.sub(r"<(\w+)>\s*</\1>", "", s)
        return re.sub(r"\s+", " ", s).strip()


def drawn_pages(public, names):
    """The text of the pages a script draws (History, Get av, ...), so that it
    is in the HTML before the script runs. Each is opened in headless Chrome
    and read back, so there is one copy of the words: the page's own. A page
    that comes back all but empty stops the build."""
    quiet = type("Quiet", (SimpleHTTPRequestHandler,), {"log_message": lambda *a: None})
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(quiet, directory=str(public)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    out = {}
    try:
        for name in names:
            with tempfile.TemporaryDirectory() as profile:
                dom = subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
                                      f"--user-data-dir={profile}", "--virtual-time-budget=8000", "--dump-dom",
                                      f"http://127.0.0.1:{server.server_port}/{name}"],
                                     capture_output=True, text=True, timeout=90).stdout
            p = Plain()
            p.feed(dom)
            out[name] = p.text()
            words = len(re.sub(r"<[^>]+>", " ", out[name]).split())
            if words < 100:
                raise SystemExit(f"{name}: only {words} words came back from Chrome")
            print(f"{name}: {words} words")
    finally:
        server.shutdown()
    return out


def page_url(name):
    """The address a page is served at. Cloudflare Pages answers /games.html
    with a 308 to /games, so the sitemap, canonical and og:url must name
    /games, or search engines report them as pages with a redirect."""
    return f"{SITE}/" if name == "index.html" else f"{SITE}/{name.removesuffix('.html')}"


def main(public):
    public = Path(public)
    cat = json.loads((public / "data" / "catalog.json").read_text())
    titles = list(cat["titles"].values()) if isinstance(cat["titles"], dict) else cat["titles"]
    collections = cat.get("collections", {})
    template = (public / "title.html").read_text()
    default_image = f"{SITE}/img/og.png"
    urls = []

    near = all_related(titles)
    for t in titles:
        d = public / "t" / t["id"]
        d.mkdir(parents=True, exist_ok=True)
        image = f'{SITE}/t/{t["id"]}/poster.png' if (d / "poster.png").exists() else default_image
        (d / "index.html").write_text(title_page(t, template, image, collections, titles, near[t["id"]]))
        urls.append((f'{SITE}/t/{t["id"]}/', (t.get("updated_at") or t.get("added") or "")[:10]))

    for name, (kinds, h1, desc) in PAGES.items():
        p = public / name
        if not p.exists():
            continue
        doc = p.read_text()
        listed = [t for t in titles if t.get("kind") in kinds]
        url = page_url(name)
        doc = set_head(doc, head_tags(h1, desc, url, default_image))
        if name == "index.html":
            groups = "".join(f'<h2><a href="/{KIND_PAGE[k][:-5]}">{e(KIND_PAGE[k][:-5].capitalize())}</a></h2>'
                             + title_list([t for t in titles if t.get("kind") == k])
                             for k in KIND_PAGE if any(t.get("kind") == k for t in titles))
            body = f'<h1>{e(h1)}</h1><p>{e(desc)}</p>{groups}'
        else:
            body = f'<h1>{e(h1)}</h1><p>{e(desc)}</p>{title_list(listed)}'
        doc = set_app(doc, f'<div class="wrap">{body}</div>')
        p.write_text(doc)
        newest = max((t.get("updated_at") or t.get("added") or "" for t in listed), default="")[:10]
        urls.append((url, newest))

    drawn = drawn_pages(public, [n for n in OTHER_PAGES if (public / n).exists()])
    for name, desc in OTHER_PAGES.items():
        p = public / name
        if not p.exists():
            continue
        h1 = re.search(r"<title>(.*?)</title>", p.read_text(), re.S)
        title = h1.group(1) if h1 else "Asciiverse"
        doc = set_head(p.read_text(), head_tags(html.unescape(title), desc, page_url(name), default_image))
        p.write_text(set_app(doc, f'<div class="wrap">{drawn[name]}</div>'))
        urls.append((page_url(name), ""))

    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, mod in urls:
        sm.append(f"<url><loc>{e(loc)}</loc>" + (f"<lastmod>{mod}</lastmod>" if mod else "") + "</url>")
    sm.append("</urlset>")
    (public / "sitemap.xml").write_text("\n".join(sm) + "\n")
    (public / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print(f"{len(titles)} title pages, {len(urls)} sitemap entries")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "public")
