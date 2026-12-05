# -*- coding: utf-8 -*-
"""把 books/ 下的 EPUB 批量转成结构化 markdown，输出到 md/。

章节标题从 toc.ncx 取，比正文里的裸标题可靠。
用法: python scripts/build_library.py
"""
import glob
import io
import os
import re
import sys
import zipfile
from urllib.parse import unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from epub2md import find_opf, spine_paths, to_markdown  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS = os.path.join(ROOT, "books")
MD = os.path.join(ROOT, "md")

TARGETS = {
    "开启自我改变的原动力": ("认知觉醒", "认知觉醒：开启自我改变的原动力", "周岭 · 2020"),
    "青少年学习版": ("认知觉醒-青少年学习版", "认知觉醒：伴随一生的学习方法论（青少年学习版）", "周岭"),
    "认知驱动": ("认知驱动", "认知驱动：做成一件对他人很有用的事", "周岭"),
}

SKIP_LABELS = {"目录"}


def parse_ncx(zf):
    ncx_name = None
    for n in zf.namelist():
        if n.lower().endswith(".ncx"):
            ncx_name = n
            break
    if not ncx_name:
        return []
    xml = zf.read(ncx_name).decode("utf-8", "ignore")
    base = os.path.dirname(ncx_name)
    out = []
    for block in re.findall(r"<navPoint\b.*?</navPoint>", xml, re.S):
        label_m = re.search(r"<text>(.*?)</text>", block, re.S)
        src_m = re.search(r'<content\s+src="([^"]+)"', block)
        if not (label_m and src_m):
            continue
        label = re.sub(r"\s+", " ", label_m.group(1)).strip()
        src = unquote(src_m.group(1)).split("#")[0]
        path = os.path.normpath(os.path.join(base, src)).replace("\\", "/")
        out.append((label, path))
    return out


def build_one(epub_path, out_name, title, subtitle):
    with zipfile.ZipFile(epub_path) as zf:
        opf = find_opf(zf)
        order = spine_paths(zf, opf)
        ncx = parse_ncx(zf)
        raw_pages = []
        for path in order:
            try:
                raw_pages.append((path, zf.read(path).decode("utf-8", "ignore")))
            except (KeyError, IsADirectoryError):
                raw_pages.append((path, None))

    title_by_path = {}
    for label, path in ncx:
        title_by_path.setdefault(path, label)

    chunks = [
        "# " + title,
        "",
        "> " + subtitle + " · 本地离线版（由 EPUB 转换，仅供个人阅读检索）",
        "",
        "---",
        "",
    ]

    for path, html in raw_pages:
        if html is None:
            continue
        label = title_by_path.get(path)
        if label in SKIP_LABELS:
            continue
        md = to_markdown(html)
        if len(md) < 5:
            continue
        if label:
            chunks.extend(["", "## " + label, ""])
        chunks.append(md)

    text = "\n\n".join(chunks)
    text = re.sub(r"^##\s*\[.*?\]\s*$", "", text, flags=re.M)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    # 合并连续重复标题
    lines = text.split("\n")
    out_lines = []
    for ln in lines:
        if ln.startswith("## ") and out_lines:
            prev = None
            for p in reversed(out_lines):
                if p.strip():
                    prev = p.strip()
                    break
            if prev == ln.strip():
                continue
        out_lines.append(ln)
    text = "\n".join(out_lines)

    os.makedirs(MD, exist_ok=True)
    out = os.path.join(MD, out_name + ".md")
    with io.open(out, "w", encoding="utf-8") as f:
        f.write(text)
    return out, len(text), len(re.findall(r"^## ", text, re.M))


def main():
    epubs = glob.glob(os.path.join(BOOKS, "*.epub"))
    if not epubs:
        raise SystemExit("books/ 下没有 epub")
    for p in epubs:
        name = os.path.basename(p)
        hit = None
        for key, meta in TARGETS.items():
            if key in name:
                hit = meta
                break
        if not hit:
            print("skip (unmatched):", name)
            continue
        out, size, chapters = build_one(p, *hit)
        print("OK %-34s %7d chars  %2d chapters" % (os.path.basename(out), size, chapters))


if __name__ == "__main__":
    main()
