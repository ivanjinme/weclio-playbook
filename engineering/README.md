# AI 开发团队

从任意 Pi 会话开始讨论。需要协作时，在目标项目中输入 `/team`，由当前 Agent 按需组队。

- [profiles.yaml](profiles.yaml)：四个 Paseo 角色的配置草案。无需设置全局追加提示。
- [team.md](team.md)：Pi 提示模板。复制到 `~/.pi/agent/prompts/team.md` 后，在 Pi 中执行 `/reload`。

使用前确认目标主机的 Paseo Profiles 已配置，当前会话能调用 Paseo 工具。若客户端不展开模板，可直接发送模板正文，并把第一行替换成本次要求。

```text
/team 请架构师评估刚才的方案，先不改代码
/team 按已确认的方案实现，另请一位未参与实现的 Lead Dev 独立验证
```
