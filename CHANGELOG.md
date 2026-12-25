# Changelog

## 1.5.0 - 2026-12-25

rs 1.5.0 and op 1.1.0. This release repairs wiring that had drifted, corrects advice that was wrong, and cuts what a current model does without being told.

### Changed

- `/hum` gives the rewrite first, then the score and what changed. It no longer edits its own skill file after every run. A new pattern goes to `~/.claude/rapid-stack/humanizer-patterns.md`, only after your yes, and a plugin update leaves that file alone. It uses a writing sample when you give one and no longer asks for it. The "top 3 changes" and originality sections are folded into the score and the notes for you.
- `/prm` writes prompts for any setup. It used to recommend commands, skills and agents this repo never shipped, and models from an older generation. The diagnosis table and the separate quick version are gone. You get one prompt, the assumptions and any questions.
- `/brn` works without superpowers. It skipped superpowers steps by number, and those steps are gone. It now reads the project first, then gives its understanding, one open question and the design it would build in a single message.
- `/cr` and `/sec` give the verdict first and end with what they set aside or could not check. Both reviewers are read-only and start no agents of their own. `/sec` could edit files before. On code from other people they run no tests, builds or audit commands, because those can execute what they are meant to judge.
- `/sec` follows the OWASP Top 10 of 2025 and works beyond npm projects.
- `/std` is language neutral and puts the project's own conventions first. The TypeScript, React, REST and Zod examples, the JSDoc section and the Next.js folder layout are gone.
- `/dbg` has a stronger fallback: find a case that works, trace the wrong value back, and stop after three failed ideas.
- `/10x` still writes the full analysis to a file, and now also shows the top three moves in chat.
- `/op:build` recommends a new branch when you are on `main` or `master`, wants to see each new test fail first, and reports review findings that stay open.
- `/op:spec` reads the code before it asks. Spec and plan commits leave other staged work out.
- Recipe commands from `.claude/op.json` are shown before they run, and need a yes when someone else wrote them.
- `/op:sync` checks that each target is local before it overwrites anything.

### Fixed

- The rs commands name their own agents and skills in full. `/cr` could pick up another `code-reviewer` installed on the same machine.
- `op:sync` had invalid frontmatter, because its description held an unquoted colon.
- The humanizer was 34 KB. Claude Code keeps only the start of a long skill after a compaction, so the rewrite rules could be lost. It is now a short skill with one reference file per channel.
- The design skill never mentioned its two reference files, so nothing read them.
- The design skill told you to replace native form controls. It now prefers them, because hand-made ones often break the keyboard and screen readers.
- `/vibe` showed a wrong contrast ratio in its example. It now asks for a rendered page and marks an audit made from code alone.
- In OpenCode, `/ui` opened the bundled design skill instead of ui-ux-pro-max.

### Added

- `scripts/stack.py check` tests frontmatter, skill size, references, names, versions and the OpenCode copy. `scripts/stack.py sync` writes the OpenCode copy from `plugins/rs`.
- Argument hints for every rs command.

### Credits

`/brn`, the review agents and the changes in `op` take ideas from [obra/superpowers](https://github.com/obra/superpowers) 7.1 (MIT), rewritten here.

## 1.4.0 - 2026-07-16

- Added the `op` plugin: go, spec, plan, build, ship, sync, show and release.

## 1.3.1 - 2026-06-10

- Real author name in the manifests.

## 1.3.0 - 2026-06-10

- Added `/mimic`.

## The humanizer before 1.5.0

- 2.2, 2026-05-06: promotional verbs, unsourced attribution, four structural markers.
- 2.1, 2026-03-30: new AI words and phrases, three LinkedIn markers.
- 2.0, 2026-03-25: detects blog, LinkedIn, email and Slack, with rules for each.
- 1.0, 2026-03-10: first release.
