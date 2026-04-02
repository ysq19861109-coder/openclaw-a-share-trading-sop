# Quick Start

## 1. Clone repo

```bash
git clone https://github.com/ysq19861109-coder/openclaw-a-share-trading-sop.git
cd openclaw-a-share-trading-sop
```

## 2. Copy skills into your OpenClaw workspace

```bash
cp -R skills/a-share-trading-sop ~/.openclaw/workspace/skills/
cp -R skills/a-share-skill-builder ~/.openclaw/workspace/skills/
```

## 3. Start from the main skill

Main skill:
- `a-share-trading-sop`

Builder skill:
- `a-share-skill-builder`

## 4. What to edit first

Recommended order:
1. adjust local paths
2. connect your market data source
3. improve script logic
4. connect cron
5. connect message delivery

## 5. First practical goal

Do not try to perfect everything first.

Start with one workflow:
- pre-market analysis
or
- sell-signal reminder
or
- post-market review

Run one module end-to-end first, then expand.
