# -*- coding: utf-8 -*-
"""清理 md/ 下转换出来的 markdown：去掉标题上的残留方括号、合并重复标题。

用法: python scripts/tidy_md.py
"""
import glob
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(ROOT, "md")

HEADING_BRACKET = re.compile(r"^(#+)\s*\[(.*?)\]\s*$", re.M)
ANY_LINK = re.compile(r"\]\([^)]*\)")


def tidy(text):
    text = ANY_LINK.sub("]", text)
    text = HEADING_BRACKET.sub(lambda m: m.group(1) + " " + m.group(2), text)

    lines = text.split("\n")
    out = []
    for ln in lines:
        if ln.startswith("#") and out:
            prev = None
            for p in reversed(out):
                if p.strip():
                    prev = p.strip()
                    break
            if prev == ln.strip():
                continue
        out.append(ln)
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def main():
    for path in sorted(glob.glob(os.path.join(MD, "*.md"))):
        text = io.open(path, encoding="utf-8").read()
        new = tidy(text)
        if new != text:
            io.open(path, "w", encoding="utf-8").write(new)
            print("tidied", os.path.basename(path))
        else:
            print("clean ", os.path.basename(path))


if __name__ == "__main__":
    main()
