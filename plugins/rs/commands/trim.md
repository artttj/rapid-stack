---
description: Simplify recently changed code without changing what it does
argument-hint: "[files]"
---

Dispatch the `rs:code-simplifier` agent on the request below. Scope is the uncommitted diff, or the last commit when the tree is clean, unless the user names something else.

When it returns, read the diff yourself and confirm the behavior is the same. Report what got simpler, the test result before and after, and any bug it saw but left alone.

$ARGUMENTS
