import shutil

import pytest

import stack


@pytest.fixture
def repo(tmp_path):
    for name in (".claude-plugin", "plugins", ".opencode"):
        shutil.copytree(stack.ROOT / name, tmp_path / name)
    shutil.copy(stack.ROOT / "CHANGELOG.md", tmp_path / "CHANGELOG.md")
    return tmp_path


def edit(path, old, new):
    text = path.read_text()
    assert old in text
    path.write_text(text.replace(old, new, 1))


def test_repository_is_clean(repo):
    assert stack.check(repo) == []


def test_unquoted_colon_in_description(repo):
    path = repo / "plugins/op/skills/sync/SKILL.md"
    edit(path, "description: ", "description: One direction only: prod to local. ")
    assert any("sync/SKILL.md: description holds" in problem for problem in stack.check(repo))


def test_skill_too_large_to_survive_compaction(repo):
    path = repo / "plugins/op/skills/go/SKILL.md"
    path.write_text(path.read_text() + "x" * stack.MAX_SKILL_BYTES)
    assert any("go/SKILL.md: over" in problem for problem in stack.check(repo))


def test_orphaned_and_missing_reference(repo):
    skill = repo / "plugins/rs/skills/design"
    (skill / "references/craft-css.md").rename(skill / "references/other.md")
    problems = stack.check(repo)
    assert any("references/craft-css.md is missing" in problem for problem in problems)
    assert any("references/other.md is never mentioned" in problem for problem in problems)


def test_unknown_plugin_name(repo):
    path = repo / "plugins/rs/commands/cr.md"
    path.write_text(path.read_text() + "\nThen use rs:nothing-here.\n")
    assert any("rs:nothing-here does not exist" in problem for problem in stack.check(repo))


def test_version_mismatch(repo):
    path = repo / "plugins/op/.claude-plugin/plugin.json"
    edit(path, '"version": "', '"version": "9')
    assert any(problem.startswith("op: plugin.json 9") for problem in stack.check(repo))


def test_stale_mirror_is_reported_and_sync_repairs_it(repo):
    (repo / ".opencode/commands/cr.md").write_text("old")
    assert [problem for problem in stack.check(repo) if "out of date" in problem]
    stack.sync(repo)
    assert stack.check(repo) == []
    assert (repo / ".opencode/README.md").exists()


def test_files_the_mirror_does_not_own_are_left_alone(repo):
    own = repo / ".opencode/node_modules/x/logo.png"
    own.parent.mkdir(parents=True)
    own.write_bytes(b"\x89PNG\xff")
    config = repo / ".opencode/opencode.json"
    config.write_text("{}")
    assert stack.check(repo) == []
    stack.sync(repo)
    assert own.exists() and config.exists()


def test_sync_keeps_a_file_without_a_source_and_check_names_it(repo):
    mine = repo / ".opencode/commands/mine.md"
    mine.write_text("local")
    stack.sync(repo)
    assert mine.read_text() == "local"
    assert any("commands/mine.md: no source" in problem for problem in stack.check(repo))


@pytest.mark.parametrize("link", [".opencode/commands/cr.md", "plugins/rs/commands/cr.md", ".opencode/skills"])
def test_symlinks_are_refused_before_anything_is_written(repo, tmp_path_factory, link):
    outside = tmp_path_factory.mktemp("outside") / "target"
    path = repo / link
    if path.is_dir():
        shutil.rmtree(path)
        outside.mkdir()
    else:
        path.unlink()
        outside.write_text("private")
    path.symlink_to(outside)
    stale = repo / ".opencode/commands/ask.md"
    stale.write_text("old")
    assert any("symlink" in problem for problem in stack.check(repo))
    with pytest.raises(stack.Symlink):
        stack.sync(repo)
    assert stale.read_text() == "old"
    assert outside.is_dir() or outside.read_text() == "private"


def test_mirror_drops_the_plugin_prefix(repo):
    for text in stack.opencode_mirror(repo).values():
        assert "rs:code-reviewer" not in text


def test_review_agents_cannot_edit(repo):
    for name in ("code-reviewer", "security-reviewer"):
        assert "Write" not in stack.split_frontmatter((repo / f"plugins/rs/agents/{name}.md").read_text())[0]
        assert "edit: deny" in (repo / f".opencode/agents/{name}.md").read_text()
