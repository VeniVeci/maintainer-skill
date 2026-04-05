#!/usr/bin/env python3
"""PR review comments parser.

Usage:
    python review_parser.py --file <path> --output <output_path>
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path


KEYWORDS = [
    "test",
    "tests",
    "regression",
    "backward",
    "compat",
    "breaking",
    "deprecat",
    "docs",
    "changelog",
    "dependency",
    "benchmark",
    "nit",
]

BLOCKER_HINTS = ["blocking", "must", "cannot", "won't merge", "before we merge", "required"]
NIT_HINTS = ["nit", "small thing", "optional", "minor"]


def read_text(path: str) -> str:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(path)

    if file_path.suffix.lower() == ".json":
        with file_path.open("r", encoding="utf-8", errors="ignore") as handle:
            return json.dumps(json.load(handle), ensure_ascii=False, indent=2)

    return file_path.read_text(encoding="utf-8", errors="ignore")


def find_lines(text: str, patterns: list[str]) -> list[str]:
    matched = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line and any(pattern.lower() in line.lower() for pattern in patterns):
            matched.append(line)
    return matched[:12]


def write_report(output_path: str, source: str, text: str) -> None:
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    lower = text.lower()
    counts = Counter()
    for keyword in KEYWORDS:
        count = lower.count(keyword)
        if count:
            counts[keyword] = count

    blockers = find_lines(text, BLOCKER_HINTS)
    nits = find_lines(text, NIT_HINTS)
    samples = [line.strip() for line in text.splitlines() if line.strip()][:12]

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("# Review Comments 分析\n\n")
        handle.write(f"来源文件：{source}\n\n")

        handle.write("## 高频关键词\n")
        if counts:
            for word, count in counts.most_common():
                handle.write(f"- {word}: {count} 次\n")
        else:
            handle.write("- [未识别]\n")
        handle.write("\n")

        handle.write("## 疑似 Blocker 语句\n")
        if blockers:
            for line in blockers:
                handle.write(f"- {line}\n")
        else:
            handle.write("- [未识别]\n")
        handle.write("\n")

        handle.write("## 疑似 Nit 语句\n")
        if nits:
            for line in nits:
                handle.write(f"- {line}\n")
        else:
            handle.write("- [未识别]\n")
        handle.write("\n")

        handle.write("## 代表性样本\n")
        if samples:
            for index, line in enumerate(samples, start=1):
                handle.write(f"{index}. {line}\n")
        else:
            handle.write("- [未识别]\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="review parser")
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
