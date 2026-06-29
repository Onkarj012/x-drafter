# content-agent (Claude Code edition)

A daily content agent that runs **inside Claude Code**. No OpenRouter, no API
key, no per-token bill — Claude Code itself is the model. One run, four stages:
**collect -> score -> draft -> review.**

The brain is three markdown files. The only code is `collect.py`, which just
fetches candidates. Everything that needs judgment — scoring and drafting — is
done by Claude Code reading the brains. The agent never publishes. You do.

## what's in here
```
CLAUDE.md                     project identity — auto-loaded every session
collect.py                    the only code: fetch GitHub trending + HN + inbox
style.md      (brain 1)       the voice contract — LAW
memory.md     (brain 2)       rotation rules + published/rejected logs
analytics.md  (brain 3)       what actually performs
inbox.md                      your daily dump (one idea/link per line)
topics/                       output notes land here
.claude/commands/
  content.md                  /content        — the full run
  content-reject.md           /content-reject — kill a topic forever
  content-publish.md          /content-publish— log a shipped post
```

## setup (~5 min)
```bash
pip install -r requirements.txt        # requests + beautifulsoup4
cd content-agent && claude             # open Claude Code in this folder
/content                               # run it with your coffee
```
That's it. `CLAUDE.md` loads automatically, the three brains get pulled in by the
command, and `collect.py` runs live each time.

## the daily loop
1. `/content` — fetches candidates, scores the top 5 (freshness / has-a-number /
   audience-match / not-saturated), drafts the top 2 in your voice, writes
   `topics/<date>.md`.
2. You read it. Kill what's weak, tweak what's good, publish yourself.
3. `/content-reject "openpilot launch"` — never suggested again.
   `/content-publish "model routing teardown - agentic workflow teardown"` — logged.

You can also just type `what should I post today` in plain chat — `CLAUDE.md`
tells Claude Code to run the same logic.

## make it yours first (before trusting the scores)
- `style.md`: replace the seeded rules with patterns from your own best posts.
- `analytics.md`: drop in real numbers from your X export. The defaults are guesses.
- Sources: add a collector to `collect.py` (a lab blog RSS, a subreddit, your
  replies). Same shape — return dicts with `source/title/desc/extra/url`.

## why this beats the script version
- No API key, no OpenRouter account, no token cost beyond your Claude Code plan.
- The "model" is already Opus-tier and you pinned it in `content.md`.
- Editing behavior = editing a markdown file. The agent doesn't get smarter;
  its files do.
