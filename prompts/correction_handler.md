# 对话纠正处理器

当用户说：

- "这个 maintainer 不会这么说"
- "他真正会卡的是向后兼容"
- "他其实对 nit 没那么在意"

处理流程：

1. 确认纠正点
2. 判断属于 Playbook 还是 Persona
3. 写入 `Correction 记录`
4. 重新生成 `SKILL.md`
