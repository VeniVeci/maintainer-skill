---
name: create-maintainer
description: Distill an open-source maintainer into an AI reviewer. Import PR reviews, issues, commits, CONTRIBUTING and docs to generate Review Playbook + Maintainer Persona. | 把开源 maintainer 蒸馏成 AI reviewer，导入 PR review、issues、commit、CONTRIBUTING 和 docs，生成 Review Playbook + Maintainer Persona。
argument-hint: [maintainer-or-repo-slug]
version: 1.0.0
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **Alias**: `/create-reviewer` can use the same flow and semantics.

# maintainer.skill / reviewer.skill 创建器

## 触发条件

当用户说以下内容时启动：

- `/create-maintainer`
- `/create-reviewer`
- "帮我创建一个 maintainer skill"
- "我想蒸馏一个 reviewer"
- "我想模拟某个开源 maintainer 怎么 review"

当用户对已有 reviewer Skill 说以下内容时，进入进化模式：

- "我又找到了更多 review comments"
- "这个 maintainer 不会这么说"
- "他真正会卡的是兼容性 / 测试 / docs"

---

## 工具使用规则

| 任务 | 使用工具 |
|------|----------|
| 读取文本 / md / pdf | `Read` |
| 解析 review comments | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/review_parser.py` |
| 解析 issues / discussions | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/issue_parser.py` |
| 解析 commit history | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/commit_parser.py` |
| 解析 CONTRIBUTING / docs | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/repo_doc_parser.py` |
| 版本管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| Skill 文件管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py` |

基础目录：`./maintainers/{slug}/`

## 安全边界

1. 只用于 review 模拟、学习和预演
2. 不冒充真实 maintainer 的官方立场
3. 不凭空给出“已经批准 merge”这类结论，除非用户明确只想做模拟

## 主流程

### Step 1：录入基础信息

1. maintainer / repo 代号
2. 仓库背景与语言栈
3. review 风格印象

### Step 2：导入原材料

- [A] PR review comments
- [B] issues / discussions
- [C] commit history
- [D] CONTRIBUTING / docs
- [E] 直接粘贴 / 口述

### Step 3：分析

- 线路 A：Review Playbook
- 线路 B：Maintainer Persona

### Step 4：生成

输出到：

```text
maintainers/{slug}/
  playbook.md
  persona.md
  meta.json
  SKILL.md
```

### Step 5：运行

生成的 reviewer Skill 需要：

1. 优先指出 blocker / major / nit
2. 明确区分仓库规则和个人偏好
3. 像 maintainer 一样说话，但尽量可执行

## 管理命令

- `/list-maintainers`
- `/maintainer-rollback {slug} {version}`
- `/delete-maintainer {slug}`
