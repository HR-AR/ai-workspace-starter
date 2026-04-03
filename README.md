# AI Workspace Starter

A template for building a persistent AI workspace. Fork this, customize the brain file, and run `claude` from the root folder.

## Structure

```
00-inbox/              Quick capture
01-projects/           Active work with deadlines
02-areas/              Ongoing responsibilities
03-resources/
  intelligence-hub/    Team status, decisions, meeting notes, Slack digest
  scripts/             Cron job scripts for automated intelligence
04-archive/            Completed work
.claude/
  skills/              Reusable prompt templates (trigger on keywords)
  agents/              Subagents with their own context windows
  rules/               Auto-loaded every session (communication style, conventions)
CLAUDE.md              Brain file — AI reads this at session start
```

## Quick Start

1. Use this template: `gh repo create my-workspace --template HR-AR/ai-workspace-starter --private`
2. Edit `CLAUDE.md` with your role, team, and priorities
3. Run `claude` from the root folder
4. Start working — the AI already knows your context

## Guide

Full setup walkthrough: https://hr-ar.github.io/ai-chief-of-staff-guide/
