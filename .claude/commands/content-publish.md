---
description: Log a shipped post to memory.md so nothing repeats
argument-hint: "[topic - format]"
allowed-tools: Read, Edit
disable-model-invocation: true
---
Append the following as a single new line under the `## recently published`
section of @memory.md, with today's date in parentheses at the end:

$ARGUMENTS

Format it like the other entries: `- <text>  (YYYY-MM-DD)`. Touch nothing else
in the file. Confirm in one line.
