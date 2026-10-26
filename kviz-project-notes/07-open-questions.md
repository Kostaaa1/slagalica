# 07 · Open questions and next steps

## Still to verify
- Exact number of silver tokens per daily login in the incumbent app.
- Whether the incumbent currently allows guest play at all.

## Decisions to make
- **App name** (then trademark check at Zavod za intelektualnu svojinu, buy .rs and .com).
- Primary mode: full 7-game match vs single quick games. Recommendation: both, build
  single-game mode first.
- Frontend stack: Expo/React Native (recommended) vs Flutter.
- What counts as a valid word in the Slagalica game (inflections, proper nouns).
- Monetization plan for later (cosmetics / season pass only).

## Immediate next steps
1. Pick a name, check trademark, buy domains.
2. Write a two-line privacy policy and terms (needed by both stores and Google sign-in).
3. Go backend skeleton: match state machine, WebSocket hub, intents/events protocol,
   guest identity.
4. Dictionary + Moj broj/Skočko generators (no content needed) → first playable games.
5. Define the content schema; continue extraction as a reference corpus, start producing
   original items.
6. Frontend: web PWA first, single quick-game flow, queue screen, one game screen end to end.
7. Launch plan: fan groups, TikTok/Reels clips, 2–3 streamers, daily puzzle share card.
