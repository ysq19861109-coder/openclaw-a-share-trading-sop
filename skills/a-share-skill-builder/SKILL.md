---
name: a-share-skill-builder
description: Build and install an OpenClaw skill for A-share trading workflows. Use when the user wants to turn an A股操盘SOP、分析流程、cron流程、提醒流程 into a reusable local skill, including naming, directory structure, SKILL.md drafting, reference file planning, script planning, and installation under the local workspace skills directory for future direct invocation.
---

# A-Share Skill Builder

Turn an A-share workflow idea into an installed local OpenClaw skill.

## Goal

Produce a reusable skill under the local workspace skills directory so future work can call the skill directly instead of redesigning the structure each time.

Default install path:
- `/Users/yaoshengqiang/.openclaw/workspace/skills/<skill-name>/`

## What this skill should build

Unless the user explicitly asks otherwise, build with this structure:

```text
<skill-name>/
├── SKILL.md
├── references/
│   └── *.md
└── scripts/
    └── *.py
```

## Standard workflow

Follow this order.

### 1. Name the skill

Prefer a short, stable, lowercase kebab-case name.

For the current A-share trading SOP, default name:
- `a-share-trading-sop`

For skills that build or scaffold other A-share skills, choose a builder-style name.

### 2. Define the scope clearly

Before writing files, lock these three things:
- what the skill does
- when it should trigger
- what it should not include yet

Default rule:
- keep one main skill
- put detailed procedures into `references/`
- put deterministic execution into `scripts/`
- do not split into many separate skills too early

### 3. Write `SKILL.md`

`SKILL.md` must contain:
- YAML frontmatter with `name` and `description`
- short body instructions
- routing rules for which reference file to read
- script mapping when scripts exist
- output style rules

Keep `SKILL.md` lean.
Do not dump all detailed SOP logic into it.

### 4. Create `references/`

Use reference files for reusable SOP logic.

Typical reference files for A-share workflows:
- `framework.md`
- `pre-market.md`
- `intraday-watch.md`
- `sell-signal.md`
- `post-market-review.md`
- `watchlist-next-day.md`
- `position-tracker.md`

Each reference file should answer:
- objective
- required checks
- decision sequence
- output template
- hard rules

### 5. Create `scripts/`

Only add scripts when deterministic execution is useful.

Typical scripts:
- `pre_market.py`
- `intraday_watch.py`
- `sell_signal.py`
- `post_market_review.py`
- `watchlist_next_day.py`
- `position_tracker.py`

Do not create fake complexity.
If scripts are not ready yet, create placeholders only when useful.

### 6. Install locally

Write files directly under:
- `/Users/yaoshengqiang/.openclaw/workspace/skills/<skill-name>/`

That counts as local installation for future use in this workspace.

### 7. Confirm completion

After writing files, report only:
- installed skill name
- install path
- created files
- next recommended file to fill

## Default design rules

- Result first.
- Keep wording simple and direct.
- Avoid manual-like writing.
- Keep skill body short.
- Put details into `references/`.
- Use one main skill before splitting.
- Name files by workflow stage.
- Prefer maintainability over cleverness.

## Output format for this builder skill

When using this skill, return:

1. Skill name
2. Install path
3. Files created
4. What is ready now
5. What should be filled next

## Current default target

If the user says “把 A股操盘流程固化成 skill 并安装”, use this target:
- skill name: `a-share-trading-sop`
- install path: `/Users/yaoshengqiang/.openclaw/workspace/skills/a-share-trading-sop/`

If the user asks to solidify the skill-building process itself, use:
- skill name: `a-share-skill-builder`
- install path: `/Users/yaoshengqiang/.openclaw/workspace/skills/a-share-skill-builder/`
