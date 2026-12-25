#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_SKILL_BYTES = 20000
MAX_DESCRIPTION_CHARS = 1024
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
OPENCODE_EDIT = {"code-reviewer": "deny", "security-reviewer": "deny", "code-simplifier": "allow"}
MIRRORED = ("agents", "commands", "skills")


class Symlink(Exception):
    pass


def symlinks(root):
    trees = [root / "plugins" / "rs", root / ".opencode"]
    found = [tree for tree in trees if tree.is_symlink()]
    for tree in trees:
        for folder in MIRRORED:
            top = tree / folder
            found += [path for path in (top, *top.rglob("*")) if path.is_symlink()]
    return sorted({path.relative_to(root).as_posix() for path in found})


def split_frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    return (match.group(1), match.group(2)) if match else (None, text)


def parse_frontmatter(block):
    fields, errors, key = {}, [], None
    for line in block.split("\n"):
        if line[:1] in (" ", "\t"):
            if key:
                fields[key] = (fields[key] + " " + line.strip()).strip()
            continue
        match = re.match(r"([A-Za-z_-]+):(?:\s+(.*))?$", line)
        if not match:
            errors.append(f"unreadable line: {line}")
            continue
        key, value = match.group(1), (match.group(2) or "").strip()
        if value in (">", ">-", "|", "|-"):
            value = ""
        elif value[:1] in ("\"", "'"):
            if len(value) < 2 or value[-1] != value[0]:
                errors.append(f"unclosed quote in {key}")
            value = value[1:-1]
        elif value[:1] != "[" and (": " in value or " #" in value or value.endswith(":")):
            errors.append(f"{key} holds ': ' or ' #' and needs quotes")
        fields[key] = value
    return fields, errors


def opencode_text(text):
    return re.sub(r"\brs:(?=[a-z])", "", text)


def opencode_agent(name, text):
    block, body = split_frontmatter(text)
    fields, _ = parse_frontmatter(block)
    edit = OPENCODE_EDIT[name]
    head = (
        f"---\ndescription: {json.dumps(fields['description'], ensure_ascii=False)}\nmode: subagent\n"
        f"permission:\n  edit: {edit}\n  write: {edit}\n  bash: ask\n---\n"
    )
    return head + opencode_text(body)


def opencode_mirror(root):
    source = root / "plugins" / "rs"
    mirror = {}
    for path in sorted(source.rglob("*")):
        relative = path.relative_to(source)
        if not path.is_file() or relative.parts[0] not in MIRRORED:
            continue
        if path.name == ".DS_Store" or "__pycache__" in relative.parts:
            continue
        text = path.read_text()
        is_agent = relative.parts[0] == "agents"
        mirror[relative.as_posix()] = opencode_agent(path.stem, text) if is_agent else opencode_text(text)
    return mirror


def existing_mirror(root):
    target = root / ".opencode"
    return {
        path.relative_to(target).as_posix(): path
        for folder in MIRRORED
        for path in (target / folder).rglob("*")
        if path.is_file() and path.name != ".DS_Store"
    }


def sync(root):
    links = symlinks(root)
    if links:
        raise Symlink(", ".join(links))
    for relative, text in opencode_mirror(root).items():
        path = root / ".opencode" / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)


def check_document(path, root):
    text = path.read_text()
    where = path.relative_to(root).as_posix()
    block, _ = split_frontmatter(text)
    if block is None:
        return [f"{where}: no frontmatter"]
    fields, errors = parse_frontmatter(block)
    problems = [f"{where}: {error}" for error in errors]
    description = fields.get("description", "")
    if not description:
        problems.append(f"{where}: no description")
    if len(description) > MAX_DESCRIPTION_CHARS:
        problems.append(f"{where}: description over {MAX_DESCRIPTION_CHARS} characters")
    if path.parent.name == "commands":
        return problems
    expected = path.parent.name if path.name == "SKILL.md" else path.stem
    if fields.get("name") != expected or not NAME.fullmatch(expected):
        problems.append(f"{where}: name does not match {expected}")
    if path.name == "SKILL.md" and len(text.encode()) > MAX_SKILL_BYTES:
        problems.append(f"{where}: over {MAX_SKILL_BYTES} bytes, the end is lost after a compaction")
    return problems


def check_references(skill, root):
    text = skill.read_text()
    where = skill.relative_to(root).as_posix()
    linked = set(re.findall(r"references/[\w.-]+\.md", text))
    shipped = {f"references/{path.name}" for path in (skill.parent / "references").glob("*.md")}
    return [f"{where}: {name} is missing" for name in sorted(linked - shipped)] + [
        f"{where}: {name} is never mentioned" for name in sorted(shipped - linked)
    ]


def plugin_names(plugin):
    names = {path.stem for path in (plugin / "agents").glob("*.md")}
    names |= {path.stem for path in (plugin / "commands").glob("*.md")}
    return names | {path.parent.name for path in (plugin / "skills").glob("*/SKILL.md")}


def check_plugin_names(plugins, root):
    known = {plugin.name: plugin_names(plugin) for plugin in plugins}
    pattern = re.compile(rf"(?<!\w)({'|'.join(sorted(known))}):([a-z0-9][a-z0-9-]*)")
    problems = []
    for plugin in plugins:
        for path in sorted(plugin.rglob("*.md")):
            for prefix, name in pattern.findall(path.read_text()):
                if name not in known[prefix]:
                    problems.append(f"{path.relative_to(root).as_posix()}: {prefix}:{name} does not exist")
    return problems


def check_versions(root):
    market = json.loads((root / ".claude-plugin" / "marketplace.json").read_text())
    problems = []
    for entry in market["plugins"]:
        manifest = json.loads((root / entry["source"] / ".claude-plugin" / "plugin.json").read_text())
        if manifest["version"] != entry["version"]:
            problems.append(f"{entry['name']}: plugin.json {manifest['version']}, marketplace {entry['version']}")
    changelog = root / "CHANGELOG.md"
    release = market["metadata"]["version"]
    if not changelog.exists() or f"## {release} " not in changelog.read_text():
        problems.append(f"CHANGELOG.md: no entry for {release}")
    return problems


def check(root):
    links = symlinks(root)
    if links:
        return [f"{link}: symlink, replace it with a real file" for link in links]
    problems = check_versions(root)
    plugins = sorted(path for path in (root / "plugins").iterdir() if path.is_dir())
    for plugin in plugins:
        for pattern in ("commands/*.md", "agents/*.md", "skills/*/SKILL.md"):
            for path in sorted(plugin.glob(pattern)):
                problems += check_document(path, root)
        for skill in sorted(plugin.glob("skills/*/SKILL.md")):
            problems += check_references(skill, root)
    problems += check_plugin_names(plugins, root)
    try:
        wanted = opencode_mirror(root)
    except (KeyError, TypeError) as error:
        return problems + [f".opencode: cannot build the mirror, {error!r}"]
    present = {name: path.read_text() for name, path in existing_mirror(root).items()}
    problems += [f".opencode/{name}: no source in plugins/rs, delete it by hand" for name in sorted(present.keys() - wanted.keys())]
    for name in sorted(wanted):
        if wanted[name] != present.get(name):
            problems.append(f".opencode/{name}: out of date, run python3 scripts/stack.py sync")
    return problems


def main(arguments):
    if arguments == ["sync"]:
        try:
            sync(ROOT)
        except Symlink as error:
            print(f"refused, symlink: {error}", file=sys.stderr)
            return 1
        return 0
    if arguments == ["check"]:
        problems = check(ROOT)
        print("\n".join(problems) or "stack check: OK")
        return 1 if problems else 0
    print("usage: stack.py check|sync", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
