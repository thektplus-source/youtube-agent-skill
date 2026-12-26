---
name: youtube-agent
description: YouTube/Shorts hook assistant (Lite edition) — 21 named hook formulas (H01–H21), each with a "fails when" note, plus a deterministic hook scorer tool. Use when asked for a video hook, an opening line, or a first-line check for a Short. The Full edition adds the script format, retention teardown loop, competitor teardown, weekly planning, and comment system.
---

> Lite edition (free). Before first use, fill in the voice slots in the first section. No slash commands: invoke by asking for the work; the agent reads this file and follows it.

## Channel voice (fill in first, read every time)

- **[YOUR CHANNEL]**: [language], [tone — e.g. warm and plain-spoken]. [Hard content rules for this channel: claims you never make, wording you always/never use, topics that are off-limits.]
- **[YOUR SECOND CHANNEL, if any]**: same slots.
- All channels: no clickbait the video doesn't pay off, no fake reviews, no third-party names/logos used as if endorsed, affiliate links always disclosed.

## Hook candidates and scoring

Given one idea, produce: 5 hook candidates from different formulas below, each scored 1–10 on curiosity gap, specificity, and payoff speed; recommend the best and say why. Run each candidate first line through `tools/hook_score.py` as well — its deterministic score is a rough, reproducible signal that sits beside the judgment scores, never replaces them.

### Hook formula taxonomy (fixed — H01–H21)

These IDs and names are the shared vocabulary for every hook you write. Rotate formulas; don't repeat the same one two days in a row. Each formula carries a "fails when" note — check it before picking the formula, not after a flop.

- **H01 Direct Callout** — "[Group], this one thing — watch." *Fails when:* the named group is a small slice of your audience; everyone else swipes in the first second.
- **H02 Myth Reversal** — "You think [common belief]. It's the opposite." *Fails when:* the belief isn't actually widely held — the reversal feels manufactured.
- **H03 Three-Second Promise** — "Give me 3 seconds — [result] changes." *Fails when:* the payoff doesn't land almost immediately; a broken speed promise costs trust on the next video too.
- **H04 Yesterday Callback** — "If [situation] happened to you yesterday, watch this." *Fails when:* the situation is rare — most viewers didn't live it and feel it isn't for them.
- **H05 Missed Count** — "You're missing [number] things." *Fails when:* the list is padded to reach the number; thin items make the count feel like a lie.
- **H06 Nobody Tells You** — "Nobody tells you this about [topic]." *Fails when:* the topic is commonly covered — the secrecy claim reads as clickbait.
- **H07 Answer at the End** — "[Question]? The answer is at the end." *Fails when:* the answer is guessable in two seconds, or the payoff is weak — viewers feel strung along.
- **H08 The Reason Behind a Detail** — "Why [specific detail] makes [result] happen." *Fails when:* the named detail never actually appears on screen.
- **H09 Pairing Clash** — "When [A] meets [B], this happens." *Fails when:* the pairing combos have already run — regulars run out of new combinations fast.
- **H10 Digit Callout** — "If your [number/date] ends in [digit], watch." *Fails when:* by design 9 of 10 viewers are excluded — rotate digits and never run it twice in a week.
- **H11 One Line Today** — "Today's one line: [short take]." *Fails when:* the line is generic enough to fit any day — nothing specific to save or share.
- **H12 Mistake Fix** — "Still doing [mistake]? Change it today." *Fails when:* almost nobody actually makes that mistake — a strawman fix earns an eye-roll.
- **H13 Symbol Meaning** — "Saw [symbol] in a dream? Here's what it means." *Fails when:* the symbol is obscure — only recent dreamers of that exact symbol stop.
- **H14 Seasonal Mood** — "Why [season/weather] makes you feel [emotion]." *Fails when:* the season or weather doesn't match what your audience is living through that week.
- **H15 Type Reaction** — "How a [personality type] reacts when [situation]." *Fails when:* the portrayal is a flat stereotype — that type's own viewers dispute it.
- **H16 One Draw** — "One [card/object] has a message for you today." *Fails when:* the reading could fit any draw — no concrete image or word to hold onto.
- **H17 Before the Famous One** — "Before [famous topic], you need this first." *Fails when:* the famous topic does all the pulling and your prerequisite feels like a detour.
- **H18 One-Minute Result** — "60 seconds: [result]." *Fails when:* the video runs long or the result needs long setup — the time promise breaks.
- **H19 Know-This Change** — "Know this and [daily action] changes." *Fails when:* the change is trivial — the viewer reaction is "so what?"
- **H20 Today's Action** — "[Group], do [action] today." *Fails when:* the action is vague ("stay positive") — nothing concrete to do means nothing to remember.
- **H21 The Last Line** — "The last line is the one that matters." *Fails when:* a previous video's ending didn't pay off — the claim spends credibility the channel hasn't earned back; also fails if the middle sags.

Hook scores are a reference signal, not a promise of views. Low score = rewrite; high score ≠ guaranteed viral.

## Guardrails

- This skill writes and scores hooks; it does not upload.
- Numbers come from real data or are labeled estimates. Missing data = ask, don't invent.

## Full edition

The Full edition — available on Lemon Squeezy — adds the rest of the operating loop: the beat-by-beat script format with `[screen: ...]` screen direction and mismatch check, the retention teardown loop with a YouTube Studio CSV parser tool, the competitor teardown table system, title + thumbnail pairing checks, weekly planning, the comment triage system, Shorts extraction, the SEO package, and the one-fix channel audit.
