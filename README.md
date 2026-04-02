# OpenClaw A-Share Trading SOP

一个把 **A股操盘流程** 结构化成 **OpenClaw Skills** 的开源项目。

目标很直接：
- 把盘前分析、盘中盯盘、卖点提醒、收盘复盘、次日观察池、持仓跟踪，整理成可复用的 skill
- 让 A股交易流程从“临时判断”变成“固定 SOP + 自动化执行”
- 方便继续接 cron、企业微信、行情数据源，逐步升级成完整工作流

如果你也在折腾：
- OpenClaw
- Agent workflow
- A股操盘 SOP
- 自动提醒 / 自动复盘 / 自动观察池

这个仓库可以直接拿去改。

---

## 为什么做这个仓库

很多人做 A股分析，最后都卡在两个问题：

1. **分析不成体系**
   - 今天看这个，明天看那个
   - 没有固定框架
   - 输出不稳定

2. **流程无法复用**
   - 每次都从头写 prompt
   - 每次都重新组织步骤
   - 很难接自动化

这个仓库就是为了解决这个问题：

**先把操盘流程写成 skill，再把 skill 接到 workflow。**

一句话：

> 把 A股操盘从“靠感觉”变成“靠流程”。

---

## 这个仓库里有什么

```text
skills/
  a-share-trading-sop/
  a-share-skill-builder/
```

### 1) `a-share-trading-sop`
核心 A股操盘 skill，负责方法论本身。

当前已包含：
- 盘前分析 `pre-market`
- 盘中盯盘 `intraday-watch`
- 卖点提醒 `sell-signal`
- 收盘复盘 `post-market-review`
- 次日观察池 `watchlist-next-day`
- 持仓跟踪 `position-tracker`

也包含了脚本骨架：
- `pre_market.py`
- `sell_signal.py`
- `post_market_review.py`

---

### 2) `a-share-skill-builder`
这是一个“造 skill 的 skill”。

作用是：
- 把 A股流程固化成 skill
- 统一目录结构
- 统一 SKILL.md 写法
- 统一 references / scripts 分层方式
- 方便后续继续扩展更多交易类 skill

---

## 适合谁

这个仓库适合：

- 想把自己的 A股操盘流程写成 agent skill 的人
- 想把盘前 / 盘中 / 收盘流程自动化的人
- 想把企业微信提醒、cron 调度、脚本执行串起来的人
- 想研究 OpenClaw skill 设计的人
- 想把交易 SOP 做成可复用资产的人

---

## 当前状态

这是一个 **公开初版**。

### 已经有的
- skill 结构
- 主 skill
- builder skill
- 6 个核心 SOP reference 文件
- 3 个关键脚本骨架
- 可直接继续扩展的目录结构

### 还没完全补完的
- 实时行情数据接入
- 真实卖点逻辑
- 真正可实盘用的信号引擎
- 更通用的路径处理
- 更完整的输出示例

所以你可以把它理解成：

**一个已经成型的开源骨架，而不是最终成品。**

---

## 仓库结构

```text
openclaw-a-share-trading-sop/
├── skills/
│   ├── a-share-trading-sop/
│   └── a-share-skill-builder/
├── examples/
│   ├── output-example.md
│   └── quickstart.md
├── CONTRIBUTING.md
├── README.md
├── LICENSE
└── .gitignore
```

---

## 快速开始

### 1. Clone

```bash
git clone https://github.com/ysq19861109-coder/openclaw-a-share-trading-sop.git
cd openclaw-a-share-trading-sop
```

### 2. 复制到本地 OpenClaw workspace

```bash
cp -R skills/a-share-trading-sop ~/.openclaw/workspace/skills/
cp -R skills/a-share-skill-builder ~/.openclaw/workspace/skills/
```

### 3. 继续改造

建议先做一件事跑通：
- 盘前分析
- 卖点提醒
- 收盘复盘

先跑通一个，再扩展其他模块。

详细说明见：
- [Quick Start](examples/quickstart.md)
- [Output Example](examples/output-example.md)

---

## 推荐使用方式

最推荐的思路是三层：

### 1. Plugin 层
负责接能力：
- 行情数据
- 新闻/公告
- 企业微信
- Runtime

### 2. Skill 层
负责方法论：
- 盘前看什么
- 盘中怎么看
- 卖点怎么判
- 收盘怎么复盘

### 3. Workflow 层
负责执行：
- cron 调度
- 自动提醒
- 定时复盘
- 次日观察池推送

一句话：

**Plugin 提供能力，Skill 提供方法，Workflow 负责运行。**

---

## 接下来最值得补的东西

如果你想一起把这个项目做强，优先级建议是：

1. 补 `watchlist_next_day.py`
2. 接实时数据源
3. 把脚本从骨架升级成真实分析脚本
4. 增加 output examples
5. 增加更通用的安装说明
6. 增加 cron 配置模板

如果你愿意参与，见：
- [Contributing](CONTRIBUTING.md)

---

## 欢迎 Star

如果这个项目对你有启发，欢迎点个 **Star**。

如果你也在做：
- OpenClaw skill
- A股自动化分析
- 交易工作流 Agent 化

也欢迎提 issue 或直接一起改。

---

## License

MIT
