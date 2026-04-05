#!/usr/bin/env python3
"""Issue/discussion parser."""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path


KEYWORDS = [
    "bug",
    "repro",
    "minimal",
    "example",
    "docs",
    "question",
    "support",
    "duplicate",
    "breaking",
    "compat",
]


def read_text(path: str) -> str:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(path)
    if file_path.suffix.lower() == ".json":
        return json.dumps(json.loads(file_path.read_text(encoding="utf-8", errors="ignore")), ensure_ascii=False, indent=2)
    return file_path.read_text(encoding="utf-8", errors="ignore")


def write_report(output_path: str, source: str, text: str) -> None:
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    counter = Counter()
    lowered = text.lower()
    for keyword in KEYWORDS:
        count = lowered.count(keyword)
        if count:
            counter[keyword] = count

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("# Issues / Discussions 分析\n\n")
        handle.write(f"来源文件：{source}\n\n")
        handle.write("## 高频主题\n")
        if counter:
            for word, count in counter.most_common():
                handle.write(f"- {word}: {count} 次\n")
        else:
            handle.write("- [未识别]\n")
        handle.write("\n")

        handle.write("## 代表性片段\n")
        if lines:
            for index, line in enumerate(lines[:12], start=1):
                handle.write(f"{index}. {line}\n")
        else:
            handle.write("- [未识别]\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="issue parser")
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
