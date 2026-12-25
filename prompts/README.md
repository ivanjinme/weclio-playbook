# 常用提示词

## [`/retro`](retro.md) · 人机协作复盘

在有协作记录的会话里使用。复盘你和 Agent 各自做了哪些判断、哪里出现偏差，以及怎样用更小的改动让下一次做得更好。

```text
/retro
/retro 只看方案被推翻的那一轮，哪些信息你当时已经有了？
/retro 哪些反馈体现了我的个人偏好，哪些应该写成验收标准？
```

## [`/in-your-own-words`](in-your-own-words.md) · 对齐目标

让 Agent 用你的语言、自己的话复述你的目标和正在解决的问题。

## [`/goal-oriented-action`](goal-oriented-action.md) · 从目标到行动

用自己的话重述目标和要解决的问题，再提出行动建议并说明理由。

## [`/pi-trajectory`](pi-trajectory.md) · 定位当前会话

让 Agent 核实并返回当前 Pi 会话的 JSONL 文件绝对路径，不输出会话内容。

## [`/review-fix`](review-fix.md) · 循环审查与修复

每轮由新的子 Agent 独立只读审查，主 Agent 修复根因。若连续三轮都在打补丁，暂停循环，重新思考根因。

使用前需确认能创建子 Agent，且子 Agent 可调用 [review-agent Skill](../skills/README.md)。

## 在 Pi 中启用

将本目录下的命令模板（不含 README.md）复制到 `~/.pi/agent/prompts/`，在已打开的 Pi 会话中执行 `/reload`。这是用户级安装，同一用户的新项目无需重复安装。更新模板后重新复制并加载。

验证：在 Pi 编辑器中输入 `/retro`，确认补全列表显示「复盘人机协作」。在有上下文的会话中带上关注点运行，检查回答是否聚焦指定问题。
