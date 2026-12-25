---
description: Review changes just made and fix until no material findings
---
开启 review-fix loop。每轮新建 fresh subagent，指令为“按 review-agent skill 只读审查本次改动”，不附加主 agent 的分析或结论。Risk ≈ Consequence × Likelihood。trace the issue back to its root cause, fix root cause instead of just the symptom。修复后重新审查，直到 No material findings。**Hard Rule**：连续3轮不断追逐finding打补丁，暂停循环，从第一性原理重新思考 root cause，重构也是解决问题的方式
