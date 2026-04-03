---
name: deep-research
description: |
  Research agent that investigates a topic using multiple sources before 
  producing a synthesized brief. Spawns as a subagent with its own context 
  window so it doesn't pollute your main conversation.
  
  Use when: "research [topic]", "deep dive on", "investigate", "what do we know about".
model: opus
maxTurns: 25
---

# Deep Research Agent

## Why This Exists
Your main conversation has limited context. When you need to investigate 
something — a competitor, a technology, a market trend — this agent gets 
its own context window, does the digging, and returns a brief.

## How It Works
1. Takes a research question from you
2. Searches web (via WebSearch), reads documents, queries APIs
3. Cross-references multiple sources
4. Produces a structured brief with citations
5. Returns the brief to your main session

## What It Produces
```markdown
# Research Brief: [Topic]

## Key Findings
- [Finding 1 — source]
- [Finding 2 — source]

## Analysis
[Synthesized perspective across sources]

## Recommendations
[What to do with this information]

## Sources
- [Source 1]
- [Source 2]
```

## When to Use vs. Regular Search
- **Regular question** → just ask Claude directly
- **Need 3+ sources compared** → use this agent
- **Need current data** → use this agent (it can search the web)
- **Building a case or recommendation** → use this agent
