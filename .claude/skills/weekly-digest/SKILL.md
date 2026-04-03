---
name: weekly-digest
description: |
  Generate a weekly team status digest from intelligence hub files.
  Use when: "weekly digest", "team status", "what happened this week", "weekly summary".
  Do NOT use for: daily standups, individual 1:1 prep.
---

# Weekly Digest Skill

## What It Does
Reads intelligence-hub files (team-status.md, slack-digest.md, decisions.md, meeting-notes/) and generates a single-page weekly summary.

## Steps
1. Read `03-resources/intelligence-hub/team-status.md`
2. Read `03-resources/intelligence-hub/slack-digest.md`
3. Read `03-resources/intelligence-hub/decisions.md`
4. Read any meeting notes from the past 7 days in `meeting-notes/`
5. Generate a summary with sections: Highlights, Blockers, Decisions, Action Items
6. Save to `03-resources/intelligence-hub/weekly-digest-YYYY-MM-DD.md`

## Output Format
```
# Weekly Digest — [Date Range]

## Highlights
- [What went well, what shipped, what moved forward]

## Blockers
- [What's stuck, who needs help]

## Decisions Made
- [Key decisions from meetings and Slack]

## Action Items
- [ ] [Action] — [Owner] — [Due]
```
