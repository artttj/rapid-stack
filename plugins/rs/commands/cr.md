---
description: Review a change and report only findings that hold up
argument-hint: "[files, branch or range]"
---

Dispatch the `rs:code-reviewer` agent on the request below. Tell it the scope, which is everything uncommitted unless the user names something else, and what the change is meant to do, as far as this conversation or a plan says. Do not tell it what you expect it to find.

Say whether the code is the user's own. For a branch or pull request from someone else, tell it to run nothing from the code.

When it returns, open the cited lines and check each finding before you pass it on. Give the verdict first, then the findings, worst first. Say which ones you dropped and why. Do not fix anything unless the user asked for that.

$ARGUMENTS
