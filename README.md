# YouTube Agent Skill — Shorts-first, retention-driven

A production assistant for Claude (and any agent that reads SKILL.md files)
that runs a Shorts channel like an operation, not a guessing game: hook-scored
scripts with on-screen direction written into every beat, a retention teardown
loop that feeds fixes straight into the next video, and a competitor teardown
system that shares one formula vocabulary with your scripting.

Built for creators who publish Shorts daily or near-daily and are tired of
"post and pray."

**This repository is the free Lite edition** — the hook system and the scorer
tool. The rest of the operating loop is the Full edition — available on Gumroad:
https://thektsolution.gumroad.com/l/youtube-agent-skill-full-edition

## What Lite includes

- **Hook system, not hook vibes.** 21 named hook formulas (H01–H21), each with
  a "fails when" note so you know when *not* to use it. Five candidates per
  idea, scored on curiosity gap, specificity, and payoff speed — plus a small
  deterministic scorer tool that gives the same line the same score every run.

## What the Full edition adds

- **Scripts with screen direction.** Every beat carries a `[screen: ...]`
  line, so what viewers see and what the narration says are checked against
  each other while writing — not after the edit.
- **Retention teardown loop.** Feed it a YouTube Studio retention export; the
  parser tool names the exact drop seconds. The teardown maps each drop to
  the line that was on screen, labels the cause, and writes the fix as a
  replacement line your next script can use verbatim.
- **Competitor teardown table.** One fixed format — first line, hook formula
  ID, title formula, thumbnail text, CTA, length, takeaway — plus a forced
  "what we are NOT copying and why" line. Labels accumulate across weeks
  because scripting and teardown share the same H01–H21 taxonomy.
- **Title + thumbnail as a pair.** Checked together for duplication,
  truncation, and a single clear curiosity gap; delivered as 3 ranked pairs.
- **The weekly operating kit.** Weekly plan fitted to the hours you actually
  have, comment triage (question / correction / praise / bait) with replies
  in your voice, SEO package, Shorts extraction from long videos, and a
  channel audit that ends in exactly one fix.

## Who it's for

- Shorts-first creators (any niche) publishing 3+ times a week
- Small teams/agencies running several small channels
- Anyone whose retention graphs show a first-3-seconds problem and wants a
  system, not tips

Not for: channels looking for an uploader bot (this skill writes and analyzes;
you upload), or anyone wanting guaranteed views (every score in here is
labeled a signal, not a promise).

## Install

1. Copy the `skills/youtube-agent/` folder into your Claude skills directory
   (e.g. `~/.claude/skills/` or your workspace `custom-skills/`).
2. Open `skills/youtube-agent/SKILL.md` and fill in the voice slots in the
   first section — your channel(s), tone, and hard content rules. Ten
   minutes, once.
3. The tool in `skills/youtube-agent/tools/` is plain Python 3 with zero
   dependencies — nothing to install:
   - `python3 tools/hook_score.py "your candidate first line"`
4. Invoke by asking your agent for hook candidates or a first-line check — it
   reads the skill and follows it.

## Editions

- **Lite (free, this repo):** the 21-formula taxonomy with fails-when notes +
  the deterministic hook scorer tool.
- **Full:** everything in Lite, plus the retention teardown loop and parser,
  competitor teardown system, beat/screen script format, weekly planning,
  comment system, title/thumbnail pairing, and audits. Full edition —
  available on Gumroad:
  https://thektsolution.gumroad.com/l/youtube-agent-skill-full-edition

## Honesty note

Scores are heuristics, not view predictors. The system never invents
analytics numbers — no data, no teardown. What it sells is a repeatable
process: the same checks, in the same order, on every video.

## License

MIT — see `LICENSE`.
