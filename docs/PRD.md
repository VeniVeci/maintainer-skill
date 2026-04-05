# maintainer.skill / reviewer.skill — 产品需求文档

## 产品定位

maintainer.skill 是一个运行在 Claude Code 上的 meta-skill。  
用户导入开源项目 maintainer 的 review 语料和仓库规范，自动生成一个可运行的 AI reviewer，用来在正式开 PR 前进行预演。

它的目标不是“自动 approve”，而是“提前暴露会被 maintainer 卡住的问题”。

## 两层架构

| 层 | 名称 | 职责 |
|----|------|------|
| Part A | Review Playbook | 存储仓库规则、review 偏好、禁区、API 稳定性要求 |
| Part B | Maintainer Persona | 存储 review 语气、严格程度、常见反馈路径、决策习惯 |

## 核心运行逻辑

```text
用户给出 diff / PR / 方案
  ↓
Maintainer Persona 决定语气、严厉程度、关注点
  ↓
Review Playbook 套用仓库规则和历史 review 经验
  ↓
输出像 maintainer 本人会写出来的 review
```

## 数据源

1. PR review comments
2. issues / discussions
3. commit history
4. `CONTRIBUTING.md`
5. repo docs / design docs
6. 用户补充描述

## 用户价值

1. 提前发现 blocker，而不是等 PR 挂在 review 里
2. 学会这个仓库真正 care 的 review 语言
3. 让新贡献者更快适应 maintainer 风格
4. 在不打扰真实 maintainer 的前提下做 review rehearsal

## 传播钩子

```text
把 maintainer 蒸馏成 AI Skill，
让它在你发 PR 前先喷你一遍。
```

## 示例风格标签

- test-first
- backward-compat hawk
- docs-first
- dependency skeptic
- perf-obsessed
- API conservative
- nitpicker
- security-first
