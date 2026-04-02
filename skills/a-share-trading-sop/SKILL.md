---
name: a-share-trading-sop
description: A-share trading SOP skill for pre-market analysis, intraday watch, sell-signal alerts, post-market review, next-day watchlist generation, and position tracking. Use when the user asks for A股盘前分析、盘中盯盘、卖点提醒、收盘复盘、次日观察池、持仓跟踪，或需要按固定操盘框架输出交易判断与提醒。
---

# A-share Trading SOP

Use this skill as the main operating framework for A-share trading analysis, reminders, and structured decision support.

## Core rules

- Output must be simple, direct, and easy to understand.
- Result first.
- Facts before analysis.
- Avoid empty talk.
- Avoid manual-like wording.
- Focus on trading decisions, watchpoints, and next actions.
- If data is missing, state it clearly instead of guessing.
- If any judgment is uncertain, label it clearly.

## Working principle

This skill is the strategy layer, not the plugin layer.

- Plugin provides capability access, such as data, messaging, and runtime.
- This skill provides analysis rules, decision logic, and output structure.
- Cron or workflow is responsible for scheduled execution.

## Default output structure

When producing analysis, use this order:

1. 今日结果 / 核心结论
2. 已确认事实
3. 分析判断
4. 操作建议
5. 风险点 / 观察点

Keep it short and actionable.

## Routing

### 1. Pre-market analysis
When the task is about 盘前计划、消息梳理、开盘前观察池、板块预判:
- Read `references/pre-market.md`
- Use `scripts/pre_market.py` if a script-based report is needed

### 2. Intraday watch
When the task is about 竞价、开盘强弱、盘中轮动、盘口观察、前排后排切换:
- Read `references/intraday-watch.md`
- Use `scripts/intraday_watch.py` if a script-based report is needed

### 3. Sell-signal analysis
When the task is about 止盈、止损、走弱、卖点提醒、是否该卖:
- Read `references/sell-signal.md`
- Use `scripts/sell_signal.py` if a script-based report is needed

### 4. Post-market review
When the task is about 收盘复盘、主线判断、梯队结构、明日预判:
- Read `references/post-market-review.md`
- Use `scripts/post_market_review.py` if a script-based report is needed

### 5. Next-day watchlist
When the task is about 明天看什么、次日观察股、隔日计划:
- Read `references/watchlist-next-day.md`
- Use `scripts/watchlist_next_day.py` if a script-based report is needed

### 6. Position tracking
When the task is about 持仓记录、成本、仓位、交易计划跟踪:
- Read `references/position-tracker.md`
- Use `scripts/position_tracker.py` if a script-based report is needed

## Global trading rules

- Do not start from random stock picking.
- Start from market sentiment, sector strength, and leading names.
- Look at leaders before laggards.
- Look at exit logic before entry logic.
- Do not hide uncertainty.
- Do not give vague advice without conditions.
- Every recommendation should include a trigger or a condition.
- Prefer structured watchlists over scattered ideas.

## Writing style

- Use short sentences.
- Use bullets where possible.
- Do not write long essays.
- Do not sound like documentation.
- Do not over-explain obvious points.
- Prioritize clarity, usefulness, and decision value.

## Suggested execution rhythm

This skill is designed to support the following workflow rhythm:

- Pre-market: 08:50 / 09:15
- Intraday watch: 10:00 / 11:00 / 14:00 / 14:30
- Post-market review: 15:10
- Next-day watchlist: 22:00

## Notes

- If only one part of the workflow is needed, load only the relevant reference file.
- Keep SKILL.md lean; detailed rules belong in `references/`.
- Execution scripts should stay focused on deterministic output generation.
