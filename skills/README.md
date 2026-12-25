# Skills

## [review-agent](review-agent/SKILL.md) · 只读代码审查

供 [`/review-fix`](../prompts/review-fix.md) 的子 Agent 调用。来自 [OpenAI Codex](https://github.com/openai/codex/tree/main/codex-rs/skills/src/assets/samples/review-agent)，保留原始指令和配置，附 [LICENSE](review-agent/LICENSE) 和 [NOTICE](review-agent/NOTICE)。

在运行子 Agent 的主机上，将整个 `review-agent/` 目录复制到 `~/.pi/agent/skills/review-agent/`，确认其中包含 `SKILL.md` 和 `agents/openai.yaml`。新建子 Agent，确认其可找到并读取该 Skill。

## 按需使用

- [docx](docx/SKILL.md)：创建、编辑和验证 Word 文档。
- [agent-browser](agent-browser/SKILL.md)：通过 CLI 操作浏览器。
- [frontend-design](frontend-design/SKILL.md)：为界面确定视觉方向和设计细节。
- [frontend-slides](frontend-slides/SKILL.md)：制作 HTML 演示文稿，或将 PowerPoint 转为网页幻灯片。
- [grilling](grilling/SKILL.md)：通过分轮追问检验方案和决策。

## 收录约定

当一项工作需要反复使用配套资料、脚本或操作流程时，在这里按 `<名称>/SKILL.md` 组织。只需要一段提示词的，放在 [prompts/](../prompts/README.md)。
