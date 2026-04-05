#!/usr/bin/env python3
"""Repository docs parser."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path


RULE_KEYWORDS = {
    "tests": ["test", "tests", "pytest", "unit", "integration"],
    "docs": ["docs", "documentation", "readme", "changelog"],
    "compat": ["compat", "backward", "deprecat", "breaking"],
    "style": ["lint", "format", "style", "typing", "type"],
    "process": ["pull request", "small", "focused", "review", "reproduce"],
}


def read_text(path: str) -> str:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(path)
    return file_path.read_text(encoding="utf-8", errors="ignore")


def extract_lines(text: str, keywords: list[str]) -> list[str]:
    matches = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line and any(keyword.lower() in line.lower() for keyword in keywords):
            matches.append(line)
    return matches[:12]


def write_report(output_path: str, source: str, text: str) -> None:
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("# Repo Docs 分析\n\n")
        handle.write(f"来源文件：{source}\n\n")
        for title, keywords in RULE_KEYWORDS.items():
            handle.write(f"## {title}\n")
            lines = extract_lines(text, keywords)
            if lines:
                for line in lines:
                    handle.write(f"- {line}\n")
            else:
                handle.write("- [未识别]\n")
            handle.write("\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="repo docs parser")
    parser.add_argument("--file", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    try:
        text = read_text(args.file)
    except FileNotFoundError:
        print(f"错误：文件不存在 {args.file}", file=sys.stderr)
        sys.exit(1)

    write_report(args.output, args.file, text)
    print(f"分析完成，结果已写入 {args.output}")


if __name__ == "__main__":
    main()
