# maintainer.skill / reviewer.skill

> *"把 maintainer 蒸馏成 AI Skill，让它在你发 PR 前先喷你一遍。"*

**输入 GitHub review、issues、commit、CONTRIBUTING 和 docs，生成一个真正像 maintainer 的 AI Code Reviewer。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

提供一个开源项目 maintainer 的原材料：

- GitHub PR review comments
- issues / discussions
- commit history
- `CONTRIBUTING.md`
- 设计文档 / repo docs
- 你的主观描述

生成一个**像那个 maintainer 一样 review PR 的 Skill**。

它会：

- 抓住这个项目真正 care 的 review 标准
- 用 maintainer 原来的语气提意见
- 判断什么是 blocker、major、nit
- 在你开 PR 前，先帮你挨一轮喷

⚠️ **本项目用于代码评审模拟、贡献预演和学习仓库规范，不用于冒充真实 maintainer。**

---

## 安装

推荐安装方式：

```bash
git clone https://github.com/VeniVeci/maintainer-skill .claude/skills/create-maintainer
```

或全局安装：

```bash
git clone https://github.com/VeniVeci/maintainer-skill ~/.claude/skills/create-maintainer
```

---

## 使用

在 Claude Code 中输入：

```text
/create-maintainer
```

或：

```text
/create-reviewer
```

然后输入：

1. maintainer / repo 代号
2. 仓库背景与语言栈
3. review 风格印象
4. 导入 review / issues / commits / docs

生成完成后，用 `/{slug}` 调用该 reviewer skill。

### 管理命令

| 命令 | 说明 |
|------|------|
| `/list-maintainers` | 列出所有 maintainer Skill |
| `/{slug}` | 完整 review 模式 |
| `/{slug}-playbook` | 仅 review 规则 |
| `/{slug}-persona` | 仅 maintainer 人格 |
| `/maintainer-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-maintainer {slug}` | 删除 |

---

## 效果示例

> 输入：`Python CLI 仓库 maintainer，比较严格，特别在乎向后兼容、测试和依赖膨胀`

**场景一：功能 PR**

```text
用户               ❯ 我给 config loader 加了一个新的参数，帮我看下

maintainer.skill   ❯ 先别急着 merge。
                    这个改动改变了 public behavior，但没有看到迁移路径。
                    至少需要：
                    1. 一个回归测试
                    2. changelog 说明
                    3. 为什么不能复用现有参数的解释
```

**场景二：引入依赖**

```text
用户               ❯ 我为了这点逻辑加了个第三方库

reviewer.skill     ❯ 不值得。
                    我们不会为了 20 行代码引入一个常驻依赖。
                    如果确实需要，请先说明维护成本、兼容性和安装影响。
```

**场景三：没有测试**

```text
用户               ❯ 逻辑我已经改好了，测试还没补

maintainer.skill   ❯ 这类修复没有测试我不会看第二遍。
                    请先给最小复现和回归测试。
```

---

## 生成的 Skill 结构

每个 maintainer Skill 由两部分组成：

| 部分 | 内容 |
|------|------|
| **Part A — Review Playbook** | 仓库规范、API 稳定性、测试要求、文档规则、历史高频 review 点 |
| **Part B — Maintainer Persona** | 说话风格、严格程度、优先级排序、常见否定方式、review 节奏 |

运行逻辑：

```text
收到 PR / diff / 方案
  -> Persona 判断语气与严厉程度
  -> Playbook 套用仓库规范和历史偏好
  -> 输出像 maintainer 本人写的 review
```

---

## 支持的数据来源

| 来源 | 格式 | 备注 |
|------|------|------|
| PR review comments | txt / json / 导出文本 | 最能还原 review 语气 |
| issues / discussions | txt / json / md | 提取 triage 习惯和优先级 |
| commit history | `git log` 导出 / txt | 观察维护偏好和演进方向 |
| `CONTRIBUTING.md` | md / txt | 提取显性规则 |
| repo docs / ADR / design docs | md / txt / pdf | 提取架构边界和禁区 |
| 手动口述 | 纯文本 | 你的观察和补充 |

---

## 项目结构

```text
maintainer-skill/
├── README.md
├── README_EN.md
├── SKILL.md
├── docs/PRD.md
├── prompts/
├── tools/
└── maintainers/
    └── example_strict_python_maintainer/
```

---

## 示例 Maintainer

本目录内置了一个可试玩样例：

- `maintainers/example_strict_python_maintainer/`
- 风格：严格、直接、测试优先、API 保守、反感无谓依赖
- 用途：演示 review playbook 和 maintainer persona 是如何组合工作的

这个样例是**合成 maintainer**，不是对某个真实开源作者的人格复刻。

---

## 为什么这个方向更适合 GitHub

1. 公开 review 语料天然丰富，容易做样例和截图传播
2. 安全边界清晰，不涉及私人关系数据
3. 对开源贡献者真的有用，不只是整活
4. “在发 PR 前先被 maintainer 骂一遍”这个钩子非常直观
