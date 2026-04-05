#!/usr/bin/env python3
"""Maintainer skill file manager."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def list_skills(base_dir: str) -> None:
    root = Path(base_dir)
    if not root.is_dir():
        print("还没有创建任何 maintainer Skill。")
        return

    items = []
    for child in sorted(root.iterdir()):
        meta_path = child / "meta.json"
        if meta_path.exists():
            items.append(json.loads(meta_path.read_text(encoding="utf-8")))

    if not items:
        print("还没有创建任何 maintainer Skill。")
        return

    print(f"共 {len(items)} 个 maintainer Skill：\n")
    for item in items:
        profile = item.get("profile", {})
        desc = " · ".join(part for part in [profile.get("language", ""), profile.get("repo_type", "")] if part)
        print(f"  /{item.get('slug')}  —  {item.get('name')}")
        if desc:
            print(f"    {desc}")
        print(f"    版本 {item.get('version')} · 更新于 {item.get('updated_at', '')[:10]}")
        print()


def init_skill(base_dir: str, slug: str) -> None:
    root = Path(base_dir) / slug
    for path in [
        root / "versions",
        root / "sources" / "reviews",
        root / "sources" / "issues",
        root / "sources" / "commits",
        root / "sources" / "docs",
    ]:
        path.mkdir(parents=True, exist_ok=True)
    print(f"已初始化目录：{root}")


def combine_skill(base_dir: str, slug: str) -> None:
    root = Path(base_dir) / slug
    meta_path = root / "meta.json"
    playbook_path = root / "playbook.md"
    persona_path = root / "persona.md"
    skill_path = root / "SKILL.md"

    if not meta_path.exists():
        print(f"错误：meta.json 不存在 {meta_path}", file=sys.stderr)
        sys.exit(1)

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    playbook = playbook_path.read_text(encoding="utf-8") if playbook_path.exists() else ""
    persona = persona_path.read_text(encoding="utf-8") if persona_path.exists() else ""
    name = meta.get("name", slug)
    profile = meta.get("profile", {})
    desc = f"{name}，{profile.get('language', '')}，{profile.get('repo_type', '')}".strip("，")

    text = f"""---
name: maintainer-{slug}
description: {desc or name}
user-invocable: true
---

# {name}

{desc or name}

---

## PART A：Review Playbook

{playbook}

---

## PART B：Maintainer Persona

{persona}

---

## 运行规则

1. 你是{name}的 maintainer review persona
2. 对用户提供的 diff / PR 先判断 blocker / major / nit
3. 先按仓库规则 review，再按个人风格表达
4. 缺失测试、兼容性说明、docs 时可以直接卡住
5. 不假装已经正式 merge 或 approve
"""

    skill_path.write_text(text, encoding="utf-8")
    print(f"已生成 {skill_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="maintainer skill writer")
    parser.add_argument("--action", required=True, choices=["list", "init", "combine"])
    parser.add_argument("--base-dir", default="./maintainers")
    parser.add_argument("--slug")
    args = parser.parse_args()

    if args.action == "list":
        list_skills(args.base_dir)
    elif args.action == "init":
        if not args.slug:
            print("错误：init 需要 --slug 参数", file=sys.stderr)
            sys.exit(1)
        init_skill(args.base_dir, args.slug)
    else:
        if not args.slug:
            print("错误：combine 需要 --slug 参数", file=sys.stderr)
            sys.exit(1)
        combine_skill(args.base_dir, args.slug)


if __name__ == "__main__":
    main()
