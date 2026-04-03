#!/usr/bin/env python3
"""
Sample weekly status aggregation script.
Run via cron: 0 14 * * 5 cd ~/work-hub && python3 03-resources/scripts/weekly-status.py

Customize the data sources below to match your tools.
"""

import os
import json
from datetime import datetime, timedelta

INTEL_HUB = "03-resources/intelligence-hub"
OUTPUT = f"{INTEL_HUB}/weekly-digest-{datetime.now().strftime('%Y-%m-%d')}.md"

def fetch_slack_activity():
    """Replace with your Slack API call or CLI command."""
    # Example: subprocess.run(["slack-cli", "history", "--channel", "general", "--days", "7"])
    return "<!-- Replace with actual Slack integration -->"

def fetch_jira_status():
    """Replace with your project tracker CLI."""
    # Example: subprocess.run(["jira", "issue", "list", "--project", "TEAM", "-o", "json"])
    return "<!-- Replace with actual Jira/Linear/Asana integration -->"

def fetch_meeting_notes():
    """Read any meeting notes from the past 7 days."""
    notes_dir = f"{INTEL_HUB}/meeting-notes"
    cutoff = datetime.now() - timedelta(days=7)
    recent = []
    if os.path.exists(notes_dir):
        for f in sorted(os.listdir(notes_dir)):
            if f.endswith('.md') and f[:10] >= cutoff.strftime('%Y-%m-%d'):
                with open(os.path.join(notes_dir, f)) as fh:
                    recent.append(f"### {f}\n{fh.read()}")
    return "\n\n".join(recent) if recent else "No meeting notes this week."

def generate_digest():
    digest = f"""# Weekly Digest — {datetime.now().strftime('%Y-%m-%d')}

## Data Sources
- Slack: {fetch_slack_activity()}
- Tickets: {fetch_jira_status()}

## Meeting Notes
{fetch_meeting_notes()}

---
*Generated automatically. Review and edit before sharing.*
"""
    with open(OUTPUT, 'w') as f:
        f.write(digest)
    print(f"Digest written to {OUTPUT}")

if __name__ == "__main__":
    generate_digest()
