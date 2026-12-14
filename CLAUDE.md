# Little WOW Lab media repo

Public hosting for Little WOW Lab social media images and videos, plus the weekly content system.

- Read BRAND.md (facts and hard rules), CREATIVE.md (the quality bar), DAILY.md (daily run) and PLAYBOOK.md (Sunday research/planning) before any content work.
- Music: tools/music.py bakes a track from music/LIBRARY.md into the video, synced to the reveal. mp3s are never committed.
- Agents live in .claude/agents: scout, analyst, strategist, creator, reviewer, publisher.
- Render media: `python3 tools/render.py content/<week>/plan.json` (needs playwright + ffmpeg).
- Everything in this repo is public. Never commit the workbook PDF, templates, credentials, or the owner's personal data.
- Daily automatic run: follow DAILY.md. The owner gave standing approval on 2026-12-14 for daily posting without asking him; the independent reviewer agent is the gate. Never spend money (no Metricool/Gemini upgrades or purchases).
