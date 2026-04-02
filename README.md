# OpenClaw A-Share Trading SOP

A small public repository for building A-share trading workflows with OpenClaw skills.

## What is included

```text
skills/
  a-share-trading-sop/
  a-share-skill-builder/
```

### 1. `a-share-trading-sop`
Main skill for:
- pre-market analysis
- intraday watch
- sell-signal reminders
- post-market review
- next-day watchlist
- position tracking

### 2. `a-share-skill-builder`
Builder skill for turning an A-share workflow into a reusable local OpenClaw skill.

## Current status

This is an early public version.

What is ready:
- skill structure
- core SOP references
- basic script skeletons
- reusable skill-building workflow

What is not fully ready yet:
- real-time market data integration
- production-grade signal logic
- portable environment abstraction

## Repository structure

```text
openclaw-a-share-trading-sop/
├── skills/
│   ├── a-share-trading-sop/
│   └── a-share-skill-builder/
├── README.md
├── LICENSE
└── .gitignore
```

## How to use

### Option 1: Copy into local OpenClaw workspace
Copy the skill folders into your local workspace skills directory.

Example:

```bash
cp -R skills/a-share-trading-sop ~/.openclaw/workspace/skills/
cp -R skills/a-share-skill-builder ~/.openclaw/workspace/skills/
```

### Option 2: Read and adapt manually
You can also use the skill files as templates and adapt paths, scripts, and cron jobs for your own environment.

## Notes

- Some script paths and workflow assumptions were created in a personal local environment and may need adjustment.
- This repository is intended as a free public starter version.
- If you want a stronger version, the next step is to connect real market data and improve script logic.

## Suggested next improvements

- add `watchlist_next_day.py`
- add real data input
- make script paths more portable
- add output examples
- add installation helper scripts

## License

MIT
