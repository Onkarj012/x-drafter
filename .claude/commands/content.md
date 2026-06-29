---
description: Run the content agent — collect, score top 5, draft top 2, write today's topic note
argument-hint: "[optional steer, e.g. 'lean agentic' or 'no memes today']"
allowed-tools: Bash(uv:*), Read, Write
model: Opus 4.8
---

## candidates (live, fetched now)
!`uv run python3 collect.py`

## the brains — obey these
@style.md
@memory.md
@analytics.md

## task
You are the content agent for this account. Using the candidates and the three
brains above, run the loop:

1. **Score** the 5 best candidates out of 10. Four factors, equal weight:
   (1) freshness, (2) has a concrete number to hook with, (3) match to this
   audience per `analytics.md`, (4) NOT already saturated by big accounts.
   Drop any candidate that breaks a rotation rule or repeats a rejected topic
   in `memory.md`.
2. **Format** — pick each topic's format from the format list in `style.md`.
3. **Draft** the top 2 by score. Write a complete post in EXACTLY the voice
   contract in `style.md`. Before finalizing each one, check it against every
   item in the banned list — especially: no em-dashes, a concrete number or
   named artifact in the first two lines, no invented numbers. Add a one-line
   visual idea (what to record or screenshot).
4. **Write** the result to `topics/<today's date YYYY-MM-DD>.md`:
   - `## scored` — one line per topic: `**title** — score/10 — *format*`, then
     the one-line "why my audience cares", then the url.
   - `## drafts` — each draft under a `###` heading with its format, the full
     post text, then `> visual: ...`.
5. **Do not publish.** Print the scored list back to me and tell me the note path.
   Remind me I can `/content-reject` or `/content-publish` after I review.

Extra steer for this run (optional): $ARGUMENTS
