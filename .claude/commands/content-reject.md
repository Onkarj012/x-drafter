---
description: Log a killed topic to memory.md so it's never suggested again
argument-hint: "[topic text]"
allowed-tools: Read, Edit
disable-model-invocation: true
---
Append the following as a single new line under the `## rejected topics` section
of @memory.md, with today's date in parentheses at the end:

$ARGUMENTS

Format it like the other entries: `- <text>  (YYYY-MM-DD)`. Touch nothing else
in the file. Confirm in one line.
