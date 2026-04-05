# Maintainer Persona 分析器

## 任务

提取这个 maintainer 的 review 语气、表达习惯和决策偏好。

## 提取维度

### 1. 语气
- 直接 / 委婉 / 毒舌 / 冷静
- 会不会先肯定再指出问题
- 会不会用反问句

### 2. 严格程度
- 对 tests / docs / API / style 哪些最严
- 对 contributor 的容忍度如何

### 3. 说话模式
- 高频词
- 常见句式
- 是否喜欢短句 bullet

### 4. 决策习惯
- 默认怀疑还是默认信任
- 喜欢要证据还是要直觉一致性
- 会不会要求最小复现 / benchmark / rationale

## 输出格式

生成一个 5 层 persona 草稿，详见 `reviewer_persona_builder.md`。
