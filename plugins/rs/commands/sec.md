---
description: Security review of a change, each finding with its attack path
argument-hint: "[files, branch or range]"
---

Dispatch the `rs:security-reviewer` agent on the request below. Tell it the scope, which is everything uncommitted unless the user names something else, and who can reach this code, as far as you know.

Say whether the code is the user's own. For a branch or pull request from someone else, tell it to run nothing from the code.

When it returns, open the cited lines and check each attack path before you pass it on. Give the verdict first, then the findings, worst first, then what was not checked. Do not fix anything unless the user asked for that.

$ARGUMENTS
