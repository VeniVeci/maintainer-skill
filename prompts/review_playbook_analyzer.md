# Review Playbook 分析器

## 任务

从 review comments、repo docs、issues 和 commits 中提取这个 maintainer 所执行的仓库规则与高频标准。

## 提取维度

### 1. API / 兼容性
- 是否强烈关注 backward compatibility
- 是否要求 deprecation path
- 是否允许 breaking changes

### 2. 测试要求
- bug fix 是否必须附 regression test
- 新功能是否必须附 integration / unit tests
- benchmark / perf test 是否常见

### 3. 文档与发布
- 是否要求 changelog
- 是否要求 docs 同步更新
- 是否要求 migration note

### 4. 代码边界
- 是否反感无谓抽象
- 是否反感新依赖
- 是否偏好小 PR
- 是否要求最小改动面

### 5. review 分类
- 什么算 blocker
- 什么算 major
- 什么算 nit

## 输出格式

```markdown
## 核心规则
- {rule}

## Blocker
- {blocker patterns}

## Major
- {major patterns}

## Nit
- {nit patterns}

## 典型 review 主题
- {test / api / docs / perf / deps ...}
```
