# 01 · Project goals

## Vision

A free, fast, fair place to play the seven Slagalica-format games against real people,
on web and mobile, with real-time matches, practice modes, statistics and a ranking
system people actually compete in.

## The seven games

| Game | Format (TV rules, simplified) | Content needed | Priority |
|------|-------------------------------|----------------|----------|
| Slagalica | 12 letters, longest valid word | Serbian dictionary only | Day one (no content DB) |
| Moj broj | reach target with 6 numbers | none, generated | Day one (no content DB) |
| Skočko | mastermind with symbols | none, generated | Day one |
| Spojnice | match 10 left items to 10 right items | pairs DB | Key game |
| Ko zna zna | buzz-in general knowledge, +10 / -5 | questions DB | Key game |
| Korak po korak | 7 clues revealed one by one, points decrease | clue sets DB | Key game |
| Asocijacije | 4 columns × 4 fields, column + final solutions | puzzles DB (creative) | Key game, flagship |

Key games for content extraction: Asocijacije, Ko zna zna, Spojnice, Korak po korak.
The first three games need no content database and can ship immediately.

## Feature list (as discussed)

**Core, launch**
- Quick match queue (GeoGuessr-style): press one button, get an opponent within seconds,
  matched by rating band.
- Real-time 1v1 matches over WebSockets.
- Practice mode: single games, no timer, no rating.
- Guest play with device identity; optional account linking later.
- Cross-play between web and mobile from day one (keeps the queue full).

**Soon after**
- Google / Facebook / Apple sign-in (Apple is mandatory on iOS if any other social login exists).
- Statistics per game and per player.
- Ranking system with seasons and tiers (Glicko-2, not plain Elo).
- Friend challenges by link (works in Viber groups).
- Local play over Bluetooth / same room code.

**Later**
- Daily shareable puzzle (Wordle-style loop).
- Weekly scheduled tournament.
- Spectate and replays.
- User-submitted content with a review queue.
- Cosmetic monetization only (never gate games behind currency).

## Platforms and order

1. Web as a PWA (free, no store review, where clips and streamers send people).
2. Android.
3. iOS last (needs a Mac, $99/year, stricter review).

Suggested frontend stack: React Native via Expo with web support, so web and native
share one codebase and one WebSocket protocol.

## Division of work

- Backend: Kosta, entirely in Go.
- Frontend: built with Claude.
- Content pipeline: Kosta, currently extracting data from ~2 000–3 000 YouTube episodes.

## Early decision to make

Primary mode: full 7-game match (~12 min, feels like the show) or single quick games
(~90 s, fits a bus ride)? The incumbent only offers full matches. A "jedna igra" quick
mode is the simplest wedge and the easiest thing to build first. Recommendation: support
both, build single-game mode first.
