# content-agent

A content agent for an AI builder's X account. **Claude Code is the agent** —
there is no external model call and no API key. The brain lives in three markdown
files; one small Python script (`collect.py`) is the only code, and it only
fetches candidates. All scoring and drafting is done by you, Claude Code,
reading the brains.

If `collect.py` is deleted tomorrow, the brain survives. It's all in the files.

## the loop
- `/content` — fetch candidates (GitHub trending + Hacker News + `inbox.md`),
  score the top 5, draft the top 2, write `topics/<date>.md`. The human reviews,
  kills what's weak, and publishes.
- `/content-reject "<topic>"` — log a killed topic so it's never suggested again.
- `/content-publish "<topic - format>"` — log a shipped post so nothing repeats.

## the brains — read before suggesting anything
- `style.md` — the voice contract. It is **law**. Check every draft against its
  banned list before finalizing.
- `memory.md` — rotation rules + published/rejected logs. Never violate a
  rotation rule; never resurface a rejected topic.
- `analytics.md` — what actually performs. Optimize for this, not for vibes.
- `inbox.md` — the human's daily dump. Treat each non-comment line as a candidate.

## hard rules
- The agent **never publishes**. It drafts. The human ships. This is the design,
  not a limitation.
- No draft ships without a concrete number or named artifact in the first two lines.
- No em-dashes, ever. It is the #1 "written by AI" tell.
- If a number isn't verified, write "around" or cut it. Never invent a benchmark,
  star count, or stat. (The original agent's worst failure was claiming 36K stars
  on a 56K-star repo. Every failure becomes a line in one of the brains.)

## plain-chat fallback
If asked "what should I post today" without a slash command, run the same logic
as `/content`: read the three brains, run `python3 collect.py`, score, draft.
The commands just make it one keystroke.

## making it yours (do this before trusting the scores)
`style.md` and `analytics.md` ship seeded with placeholders. Replace `style.md`
with patterns from your own best posts, and `analytics.md` with real numbers from
your X export — otherwise the agent optimizes for guesses, not your audience.
