# rapid-stack for OpenCode

Same commands, ported to OpenCode.

## Install

Symlink or copy this directory into your project, or merge into `~/.config/opencode/`:

```bash
# project-local
git clone https://github.com/artttj/rapid-stack.git /tmp/rapid-stack
cp -R /tmp/rapid-stack/.opencode/* .opencode/

# or global
cp -R /tmp/rapid-stack/.opencode/* ~/.config/opencode/
```

## What works out of the box

These commands run with bundled skills and agents and need nothing else:

`/ask` `/brn` `/dbg` `/10x` `/trim` `/cr` `/hum` `/polish` `/vibe` `/std` `/prm` `/sec`

`/dbg` uses the `systematic-debugging` skill from [obra/superpowers](https://github.com/obra/superpowers) when you have it.

## What needs external skills

Three commands wrap upstream skills that aren't bundled here, same as in Claude Code. The SKILL.md format is portable, so dropping the upstream skill into `.opencode/skills/<name>/SKILL.md` makes the command work in OpenCode.

| Command | Upstream | Source |
|---|---|---|
| `/ui` | `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) — MIT |
| `/mimic` | `hue` | [dominikmartn/hue](https://github.com/dominikmartn/hue) — MIT |
| `/jobs` | `steve-jobs-perspective` | [alchaincyf/steve-jobs-skill](https://github.com/alchaincyf/steve-jobs-skill) |

Quick install: `cp -R /path/to/hue .opencode/skills/hue`. Same pattern for the others.

One caveat: Claude Code skills auto-trigger via a session bootstrap. OpenCode loads skills explicitly via the `skill` tool. The content runs in both, but skills that rely on triggering by themselves may behave differently in OpenCode.

## Format differences from the Claude Code plugin

- Agents use `mode: subagent` and a `permission` block declaring `edit`, `write`, and `bash`. Values vary per agent. `code-reviewer` and `security-reviewer` deny writes, `code-simplifier` allows them.
- Skills are read directly from `.opencode/skills/<name>/SKILL.md`. OpenCode also reads `.claude/skills/` natively, so the existing Claude Code skill layout would work too.
- Commands name skills and agents without the `rs:` prefix. `description` frontmatter and `$ARGUMENTS` placeholder work in both ecosystems.
