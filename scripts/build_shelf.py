#!/usr/bin/env python3
"""从 books.yml 生成书库首页、总表与各书 README。

用法：
    python3 scripts/build_shelf.py             # 生成站点页面与各书 README
    python3 scripts/build_shelf.py --site-only # 只生成站点页面

书目数据只维护 books.yml 一处；各书的卷、章结构从相邻项目的
book.yml（没有则 docs/contents.md）读取。
"""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = ROOT.parent
TEMPLATES = ROOT / "scripts" / "templates"


# ---------------------------------------------------------------------------
# 读取书目
# ---------------------------------------------------------------------------
def load_shelf() -> dict:
    data = yaml.safe_load((ROOT / "books.yml").read_text(encoding="utf-8"))
    books = data["books"]
    categories = data["categories"]
    for category in categories:
        category["books"] = [b for b in books if b["category"] == category["id"]]

    order = 0
    for category in categories:
        category["count"] = len(category["books"])
        for book in category["books"]:
            order += 1
            book["no"] = f"{order:02d}"
            book["search"] = " ".join(
                [
                    book["title"],
                    book["en"],
                    book["abbr"],
                    book["authors"],
                    book["tags"],
                    category["zh"],
                ]
            ).lower()
            book["scale"] = scale_text(book)
            book["catalog_scale"] = catalog_scale(book)
            book["page_base"] = book["pages"].rstrip("/") + "/"
            # 大多数译本站点都有 contents/ 与 glossary/；外链站点可以单独给出实际地址。
            book["contents_url"] = book.get("contents_url", book["page_base"] + "contents/")
            book["glossary_url"] = book.get("glossary_url", book["page_base"] + "glossary/")
    by_id = {b["id"]: b for b in books}
    data["routes"] = [
        {"name": route["name"], "desc": route.get("desc", ""),
         "books": [by_id[i] for i in route["books"] if i in by_id]}
        for route in data.get("routes", [])
    ]
    data["categories"] = categories
    data["totals"] = totals(books)
    return data


def scale_text(book: dict) -> str:
    stats = book["stats"]
    parts = []
    if stats.get("items"):
        parts.append(f"{stats['items']} 条款")
    if stats.get("chapters"):
        parts.append(f"{stats['chapters']} 章")
    if stats.get("appendices"):
        parts.append(f"{stats['appendices']} 附录")
    if stats.get("words"):
        parts.append(f"{stats['words']} 万字")
    if stats.get("figures"):
        parts.append(f"{stats['figures']} 幅图")
    if stats.get("terms"):
        parts.append(f"{stats['terms']} 术语")
    if stats.get("questions"):
        parts.append(f"{stats['questions']} 题")
    return " · ".join(parts)


def catalog_scale(book: dict) -> str:
    """总表里的两行规模：章节/字数一行，图表/术语一行。"""
    stats = book["stats"]
    first = []
    second = []
    if stats.get("items"):
        first.append(f"{stats['items']} 条款")
    if stats.get("chapters"):
        first.append(f"{stats['chapters']} 章")
    if stats.get("appendices"):
        first.append(f"{stats['appendices']} 附录")
    if stats.get("words"):
        first.append(f"{stats['words']} 万字")
    if stats.get("figures"):
        second.append(f"{stats['figures']} 幅图")
    if stats.get("terms"):
        second.append(f"{stats['terms']} 术语")
    if stats.get("questions"):
        second.append(f"{stats['questions']} 题")
    return " · ".join(first) + ("<br>" + " · ".join(second) if second else "")


def totals(books: list[dict]) -> dict:
    words = sum(b["stats"].get("words", 0) for b in books)
    figures = sum(b["stats"].get("figures", 0) for b in books)
    chapters = sum(b["stats"].get("chapters", 0) for b in books)
    return {
        "books": len(books),
        "chapters": chapters,
        "words": f"{words:.1f}",
        "words_round": str(round(words)),
        "figures": f"{figures:,}",
    }


# ---------------------------------------------------------------------------
# 读取每本书的卷与章
# ---------------------------------------------------------------------------
def chapter_label(chapter: dict) -> str:
    label = chapter.get("label")
    if label:
        return str(label)
    num = chapter.get("num", "")
    if chapter.get("appendix") or (isinstance(num, str) and not num.isdigit()):
        return f"附录 {num}"
    return f"第 {num} 章"


def read_book_structure(book: dict) -> list[dict]:
    """返回 [{label, zh, chapters: [{label, zh}]}]，按原书卷序排列。"""
    project = WORKSPACE / book["dir"]
    book_yml = project / "book.yml"

    if book_yml.exists():
        data = yaml.safe_load(book_yml.read_text(encoding="utf-8"))
        volumes = data.get("volumes") or []
        volume_meta: dict = {}
        for index, volume in enumerate(volumes):
            # YAML 1.1 会把未加引号的 `no` 解析成 False，这里一并兼容。
            label = (
                volume.get("label")
                or volume.get("no")
                or volume.get(False)
                or volume.get("id")
                or f"卷 {index + 1}"
            )
            meta = {"label": str(label), "zh": volume.get("zh", "")}
            volume_meta[index] = meta
            if "id" in volume:
                volume_meta[volume["id"]] = meta

        groups: dict = {}
        for chapter in data.get("chapters") or []:
            key = chapter.get("vol")
            if key is None and "book" in chapter:
                key = chapter["book"]
            meta = volume_meta.get(key, {"label": "", "zh": ""})
            group_key = (meta["label"], meta["zh"])
            groups.setdefault(group_key, []).append(
                {"label": chapter_label(chapter), "zh": chapter.get("zh", "")}
            )
        return [
            {"label": label, "zh": zh, "chapters": chapters}
            for (label, zh), chapters in groups.items()
        ]

    contents = project / "docs" / "contents.md"
    if contents.exists():
        text = contents.read_text(encoding="utf-8")
        groups = []
        current = None
        for line in text.splitlines():
            heading = re.search(r"<h2[^>]*>(.*?)</h2>", line)
            if heading:
                current = {"label": re.sub(r"<[^>]+>", "", heading.group(1)).strip(),
                           "zh": "", "chapters": []}
                groups.append(current)
                continue
            chapter = re.search(
                r'<span class="toc-ch-no">(.*?)</span><span class="toc-ch-title">(.*?)</span>',
                line,
            )
            if chapter:
                if current is None:
                    current = {"label": "", "zh": "", "chapters": []}
                    groups.append(current)
                current["chapters"].append(
                    {
                        "label": html.unescape(re.sub(r"<[^>]+>", "", chapter.group(1))).strip(),
                        "zh": html.unescape(re.sub(r"<[^>]+>", "", chapter.group(2))).strip(),
                    }
                )
        return groups

    return []


# ---------------------------------------------------------------------------
# 生成
# ---------------------------------------------------------------------------
def build_environment() -> Environment:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=False,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )
    env.filters["esc"] = lambda value: html.escape(str(value), quote=True)
    return env


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")
    try:
        shown = path.relative_to(ROOT)
    except ValueError:
        shown = path.relative_to(WORKSPACE)
    print(f"  wrote {shown}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--site-only", action="store_true", help="只生成书库站点页面")
    args = parser.parse_args()

    shelf = load_shelf()
    env = build_environment()

    for category in shelf["categories"]:
        for book in category["books"]:
            book["structure"] = read_book_structure(book)
            book["chapter_count"] = sum(len(g["chapters"]) for g in book["structure"])

    print("生成书库页面：")
    write(ROOT / "docs" / "index.md", env.get_template("index.md.tpl").render(shelf=shelf))
    write(ROOT / "docs" / "catalog.md", env.get_template("catalog.md.tpl").render(shelf=shelf))

    if args.site_only:
        return

    print("生成各书 README：")
    template = env.get_template("readme.md.tpl")
    for category in shelf["categories"]:
        for book in category["books"]:
            project = WORKSPACE / book["dir"]
            if not project.is_dir():
                print(f"  skip {book['dir']}（目录不存在）")
                continue
            write(project / "README.md", template.render(book=book, shelf=shelf))


if __name__ == "__main__":
    main()
