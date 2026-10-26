# Kviz project notes (working name TBD)

Notes from the planning session on 2026-10-26. Goal: build a free, ad-free, real-time
competitive quiz app based on the TV Slagalica format, as a web app and a mobile app,
to compete with Aparteko's "Slagalica" app.

## Files

| File | What it covers |
|------|----------------|
| `01-project-goals.md` | What we are building, feature list, phases, division of work |
| `02-competitor-research.md` | What was verified about the existing Slagalica app (tokens, login, reviews) |
| `03-legal.md` | Trademark, content copyright, what is safe and what is not |
| `04-strategy-and-growth.md` | How to win users, distribution channels, retention mechanics |
| `05-technical-notes.md` | Backend/real-time architecture, anti-cheat, platform choices |
| `06-content-pipeline.md` | Building the puzzle/question database from the YouTube archive and beyond |
| `07-open-questions.md` | Things still to decide or verify, and immediate next steps |

## One-paragraph summary

The incumbent app has ~7.8M users since 2012 and an official RTS licence, but its users
hate three things: the token system that limits free play, unskippable ads, and cheaters.
Our pitch is the inverse of each: unlimited free play, no ads, server-authoritative
anti-cheat with a ranking people can trust. Ship web first (PWA), then Android, then iOS.
Backend in Go (Kosta), frontend built with Claude. Content must be original, not copied
from the TV show.
