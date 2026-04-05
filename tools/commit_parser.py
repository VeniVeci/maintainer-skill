#!/usr/bin/env python3
"""Commit history parser."""

from __future__ import annotations

import argparse
import os
import re
import sys
from collections import Counter
from pathlib import Path


PREFIXES = ["fix", "feat", "docs", "test", "refactor", "perf", "chore"]
TOPICS = ["deprecat", "compat", "test", "docs", "benchmark", "release", "changelog"]


def read_text(path: str) -> str:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(path)
    return file_path.read_text(encoding="utf-8", errors="ignore")


def write_report(output_path: str, source: str, text: str) -> None:
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    prefix_counter = Counter()
    topic_counter = Counter()

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    for line in lines:
        matched = re.match(r"^([a-zA-Z]+)(\(|:|\s)", line)
        if matched:
            prefix = matched.group(1).lower()
            if prefix in PREFIXES:
                prefix_counter[prefix] += 1
        lowered = line.lower()
        for topic in TOPICS:
            if topic in lowered:
                topic_counter[topic] += 1

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("# Commit History 分析\n\n")
        handle.write(f"来源文件：{source}\n\n")
        handle.write("## 常见提交前缀\n")
        if prefix_counter:
            for prefix, count in prefix_counter.most_common():
                handle.write(f"- {prefix}: {count} 次\n")
        else:
            handle.write("- [未识别]\n")
        handle.write("\n")

        handle.write("## 常见维护主题\n")
        if topic_counter:
            for topic, count in topic_counter.most_common():
                handle.write(f"- {topic}: {count} 次\n")
        else:
            handle.write("- [未识别]\n")
        handle.write("\n")

        handle.write("## 代表性提交\n")
        for index, line in enumerate(lines[:12], start=1):
            handle.write(f"{index}. {line}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="commit parser")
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
