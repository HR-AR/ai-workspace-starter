# Workspace Context

## Role
- Title: [Your Title]
- Team Size: [Number] people across [countries/regions]
- Reports To: [Manager Name, Title]
- Key Tools: [Slack, Jira, Confluence, Teams — whatever you use]

## Team Structure
| # | Name | Role | Location | Focus Area |
|---|------|------|----------|------------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## Current Priorities (This Quarter)
1. [Priority 1]
2. [Priority 2]
3. [Priority 3]

## Intelligence Hub Routing

When answering questions, check `03-resources/intelligence-hub/` FIRST:

| Question Type | Read This File |
|---|---|
| Team capacity / who's working on what | `intelligence-hub/team-status.md` |
| Why we decided something | `intelligence-hub/decisions.md` |
| Meeting follow-ups | `intelligence-hub/meeting-notes/` |
| Slack threads / context | `intelligence-hub/slack-digest.md` |
| This quarter's focus | `intelligence-hub/priorities.md` |

## Skills

Custom skills live in `.claude/skills/`. Each skill triggers on keywords:
- "weekly digest" or "team status" → runs the weekly-digest skill
- "research [topic]" → runs the deep-research agent

## Rules

Rules in `.claude/rules/` are auto-loaded every session:
- `communication.md` — how I write emails, preferred tone
- `conventions.md` — file naming, folder structure standards

## Conventions
- Documents: UPPER_SNAKE_CASE.md
- Meeting notes: YYYY-MM-DD_topic.md
- Status updates: weekly, stored in intelligence-hub/team-status.md
