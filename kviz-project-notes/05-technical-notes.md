# 05 · Technical notes

Backend in Go. Frontend React Native via Expo (web + native from one codebase).
Real-time via WebSockets.

## Server-authoritative game state machine
- Model a match as a sequence of game phases with explicit transitions.
- Clients only send **intents**: "open field B3", "buzz", "submit word", "pick pair".
- The server decides what happened and broadcasts the result.
- This kills most cheating and makes reconnect trivial (replay current state).

## Anti-cheat (the feature nobody else in this space has)
- Server owns the timer.
- Never send Spojnice mappings or Asocijacije solutions to the client before reveal.
- Validate Slagalica words against the server dictionary, never trust the client.
- Flag sub-human reaction times; shadow-ban or rating-freeze repeat offenders.
- Rate-limit answer attempts per phase.
- Report button + review tooling.

## Reconnect handling (people notice this)
- Every match has a resumable session token.
- Keep the match alive 30–60 s on disconnect; replay full current state on return.
- Mobile networks drop constantly; the incumbent loses the game on a drop.

## Latency fairness for buzz-in games
- Ko zna zna and Korak po korak: client timestamps the buzz, sends it with the intent.
- Server accepts it only inside a tolerance window around its own clock.
- Otherwise a player in Niš always loses to a player in Belgrade.

## Matchmaking and rating
- **Glicko-2**, not plain Elo: handles players who play rarely, gives a confidence
  value usable for matchmaking bands.
- Queue by rating band, widen the band as wait time grows (GeoGuessr-style).
- **Bots as queue filler** at 3 a.m. with tunable skill. Label honestly as "trening
  protivnik", exclude from rating.

## Data and content API
- Dictionary and puzzle data behind a **versioned API**, so a wrong answer can be
  hot-fixed without an app store release.
- Store per-item difficulty: log solve rate in real matches, let the matchmaker pick
  difficulty by rating band. After six months this is a moat nobody can copy.
- Accept both Cyrillic and Latin in every input; store one normalized form.

## Platform order
1. Web PWA (free, no review, streamer/clip landing point).
2. Android.
3. iOS (Mac, $99/year, picky review for quiz apps with user content; Apple sign-in required).

## Identity
- Guest identity bound to device from the start; ranked play allowed as guest.
- Link Google / Facebook / Apple later without losing history.
