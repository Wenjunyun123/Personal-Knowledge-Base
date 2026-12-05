# -*- coding: utf-8 -*-
"""把 EPUB 转成单个 markdown 文件（按 spine 顺序，保留标题层级与段落）。

用法: python scripts/epub2md.py <book.epub> <out.md>
"""
import os
import re
import sys
import zipfile
from urllib.parse import unquote

from bs4 import BeautifulSoup
from bs4.element import NavigableString, Tag

ITEM_RE = re.compile(r'<item\s[^>]*>')
ITEMREF_RE = re.compile(r'<itemref\s[^>]*>')
HREF_RE = re.compile(r'href="([^"]*)"')
ID_RE = re.compile(r'\bid="([^"]*)"')
IDREF_RE = re.compile(r'\bidref="([^"]*)"')


def find_opf(zf):
    container = zf.read("META-INF/container.xml").decode("utf-8", "ignore")
    m = re.search(r'full-path="([^"]+)"', container)
    return m.group(1) if m else None


def spine_paths(zf, opf_path):
    opf = zf.read(opf_path).decode("utf-8", "ignore")
    base = os.path.dirname(opf_path)

    manifest = {}
    for tag in ITEM_RE.findall(opf):
        href_m = HREF_RE.search(tag)
        id_m = ID_RE.search(tag)
        if href_m and id_m:
            manifest[id_m.group(1)] = href_m.group(1)

    out = []
    for tag in ITEMREF_RE.findall(opf):
        m = IDREF_RE.search(tag)
        if not m:
            continue
        href = manifest.get(m.group(1))
        if not href:
            continue
        path = os.path.normpath(os.path.join(base, unquote(href))).replace("\\", "/")
        out.append(path)
    return out


def inline_text(node):
    if isinstance(node, NavigableString):
        return re.sub(r"\s+", " ", str(node))
    if not isinstance(node, Tag):
        return ""
    name = node.name
    inner = "".join(inline_text(c) for c in node.children)
    if name in ("em", "i"):
        return "*" + inner.strip() + "*" if inner.strip() else inner
    if name in ("strong", "b"):
        return "**" + inner.strip() + "**" if inner.strip() else inner
    if name == "br":
        return "\n"
    if name == "a":
        href = node.get("href", "")
        return "[" + inner.strip() + "](" + href + ")" if inner.strip() else ""
    if name == "img":
        alt = node.get("alt", "") or ""
        src = node.get("src", "") or ""
        return ("![" + alt + "](" + src + ")") if src else ""
    return inner


BLOCKY = ("p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "ul", "ol",
          "section", "article", "table", "tr")


def to_markdown(html):
    soup = BeautifulSoup(html, "html.parser")
    body = soup.body or soup
    lines = []

    def walk(node):
        for child in node.children:
            if isinstance(child, NavigableString):
                txt = re.sub(r"\s+", " ", str(child)).strip()
                if txt:
                    lines.append(txt)
                continue
            if not isinstance(child, Tag):
                continue
            name = child.name
            if name in ("h1", "h2", "h3", "h4", "h5", "h6"):
                text = inline_text(child).strip()
                if text:
                    lines.extend(["", "#" * int(name[1]) + " " + text, ""])
            elif name == "blockquote":
                text = inline_text(child).strip()
                if text:
                    lines.append("")
                    for ln in text.split("\n"):
                        lines.append("> " + ln.strip())
                    lines.append("")
            elif name == "li":
                text = inline_text(child).strip()
                if text:
                    lines.append("- " + text)
            elif name in ("ul", "ol"):
                walk(child)
                lines.append("")
            elif name == "hr":
                lines.extend(["", "---", ""])
            elif name in ("head", "script", "style", "nav"):
                continue
            elif name in BLOCKY:
                has_block = any(isinstance(c, Tag) and c.name in BLOCKY
                                for c in child.children)
                if has_block:
                    walk(child)
                else:
                    text = inline_text(child).strip()
                    if text:
                        lines.extend(["", text])
            else:
                walk(child)

    walk(body)
    out = "\n".join(lines)
    return re.sub(r"\n{3,}", "\n\n", out).strip()


def convert(epub_path, out_path):
    with zipfile.ZipFile(epub_path) as zf:
        opf = find_opf(zf)
        if not opf:
            raise SystemExit("找不到 OPF")
        parts = []
        for path in spine_paths(zf, opf):
            if not path.lower().endswith((".xhtml", ".html", ".htm")):
                continue
            try:
                html = zf.read(path).decode("utf-8", "ignore")
            except KeyError:
                continue
            md = to_markdown(html)
            if len(md) < 5:
                continue
            parts.append(md)
    text = "\n\n".join(parts)
    d = os.path.dirname(out_path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    return text


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit("用法: python epub2md.py <book.epub> <out.md>")
    t = convert(sys.argv[1], sys.argv[2])
    print("写入 %s — %d 字符" % (sys.argv[2], len(t)))
