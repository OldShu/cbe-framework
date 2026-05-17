# CBE-S v2.1 · 元母框架

> **Not another prompt. An operating system for AI metacognition.**
> **不是又一个提示词。是AI元认知的操作系统。**

---

## 这是什么 | What

CBE-S 是一个**模型无关的元认知协议**。它不替代你的模型，而是在推理链路中插入四层结构化自检，让AI知道自己该做什么、不该做什么。

CBE-S is a **model-agnostic metacognitive protocol**. It doesn't replace your model — it inserts four layers of structured self-audit into the reasoning chain, so AI knows what to do and what not to do.

```
输入 → C0判定门 → C语境锚定 → B边界管控 → E范式对齐 → S安全内化 → 输出
Input → C0 Gate → C Context → B Boundary → E Exemplar → S Safety → Output
```

## 为什么需要 | Why

AI最大的问题不是不够强，是不可信。**47%的企业基于AI幻觉做重大决策**（2025 Accenture）。CBE-S让AI在回答前先问自己：我够不够条件解这道题？

The biggest AI problem isn't capability — it's trustworthiness. CBE-S forces AI to ask before answering: *Am I qualified to solve this?*

## 怎么用 | Usage

### 如果你是AI Agent | If you're an AI Agent
```
打开 MOUNT.md → 执行自挂载 → 回传就绪状态
Open MOUNT.md → Run self-mount → Report readiness
```

### 如果你是人类 | If you're human
```bash
pip install requests
python cbe_agent.py
```

235行纯Python，挂载任何OpenAI兼容API。模型无关，换底座不换逻辑。

235 lines of Python. Works with any OpenAI-compatible API. Swap the model, the logic stays.

## 核心能力 | Core Capabilities

| 层 | 做什么 | 为什么重要 |
|---|--------|-----------|
| **C0** 判定门 | 信息不足直接停，不瞎推 | 拦下50%的幻觉源头 |
| **C** 语境锚定 | 锁定目标/范围/验收标准 | 防止任务漂移 |
| **B** 边界管控 | 四层红线+事实锚定 | 不编造、不越界 |
| **E** 范式对齐 | 匹配用户思维模式 | 不说废话 |
| **S** 安全内化 | 认知诚实代替外部围栏 | 安全从内部生长 |

## 与市面产品的区别 | vs Others

| 市面方案 | CBE-S |
|----------|-------|
| 关键词过滤 → 一层 | 四层结构性判定 |
| 绑特定平台 | **模型无关** |
| 没有攻防对抗 | **内置红队验证** |
| 外围围栏 | **认知姿态内化** |

## 作者 | Author

**舒鸽鸿（OldShu）** · 约束型AI建造者

> I build AI that knows what not to do.

长沙 | CBE元框架创始人 | 12年销售+AI框架

---

`cbe_agent.py` — 235行 | 协议规范见 [protocol.json](protocol.json) | AI自挂载见 [MOUNT.md](MOUNT.md)
