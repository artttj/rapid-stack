---
name: coding-standards
description: >-
  Use when writing, reviewing or refactoring code in a project that has no
  conventions of its own for the question at hand, or when someone asks for
  coding standards, naming, file or function size, error handling, or a
  baseline for a new project.
metadata:
  origin: Rewritten for rapid-stack from the ECC coding-standards skill
---

# Coding Standards

A floor for any language. The project's own rules come first: read its CLAUDE.md or AGENTS.md, its linter config and two neighbouring files, and follow what they do even where this page says otherwise. Consistent code beats code that is right in one file.

## Defaults

| Topic | Default | Why |
|---|---|---|
| File size | Under 800 lines, split by responsibility | A reader can hold it, and changes collide less |
| Function size | Under 50 lines, one job | It can be named and tested |
| Nesting | At most 4 levels, return early | The normal path stays visible |
| Data | Return new values, do not change what a caller passed in | No surprises at a distance |
| Constants | A name for a number that carries meaning | `MAX_RETRIES` explains, `3` does not |
| Names | Say what it is, with the unit: `timeout_ms`, `is_active` | Saves the comment |
| Comments | The reason, never a repeat of the code | Repeats go stale |

The numbers are a prompt to look, not a reason to split code that reads well. Local mutation inside a function is fine when it is clearer or measurably faster. In React, Redux and similar, never mutate state: `[...items].sort()`, since `sort()` changes the original.

## Errors

- Catch an error only where you can do something: retry, fall back on purpose, add context, or turn it into an answer for the user.
- Keep the cause when you rethrow: `raise ExportError(order_id) from error`, `new Error("...", { cause })`.
- Never return success after a failure, and never leave a catch block empty.
- Give each outside call a timeout. Retry only what is safe to repeat.
- Show users a plain message. Keep stack traces, queries and secrets in the log, or out of it.

## Boundaries

- Check input where it enters: request, file, queue, environment. Inside, trust your types.
- Bind query parameters. Escape on output, for the place the value lands in.
- Keep secrets out of code, logs and test data.
- Bound what can grow: page size, upload size, loops over outside data.

## Only what is needed

- Build what was asked. No option, layer or helper for a case nobody has.
- Look for an existing helper or a standard library call first.
- Copy twice before you abstract. A wrong abstraction costs more than a duplicate.
- Keep unrelated cleanup out of the change and mention it instead.

## Tests

- Test behavior through the public surface, so a refactor does not break the test.
- Name the case: `returns empty list when no order matches`.
- For a bug, write the test first and watch it fail for the reported reason.
- Mock what you do not own. A test that only checks its own mock proves nothing.

## When reviewing against this page

Report what will cost someone time or cause a bug, with `file:line` and the change to make. A project rule outranks a default here, and a style preference is not a finding.
