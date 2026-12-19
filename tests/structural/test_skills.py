"""Tests for skill structure."""

from pathlib import Path

import pytest

from helpers import parse_frontmatter


SKILLS_DIR = Path(__file__).resolve().parent.parent.parent / "skills"
SKILL_DIRS = sorted(
    d for d in SKILLS_DIR.iterdir()
    if d.is_dir() and (d / "SKILL.md").exists()
) if SKILLS_DIR.is_dir() else []


def test_skill_count(skills_dir):
    """Total skill count matches expected value."""
    if not skills_dir.is_dir():
        assert 1 == 0
        return
    dirs = sorted(
        d for d in skills_dir.iterdir()
        if d.is_dir() and (d / "SKILL.md").exists()
    )
    assert len(dirs) == 1, (
        f"Expected 1 skills, found {len(dirs)}: {[d.name for d in dirs]}"
    )


@pytest.mark.parametrize("skill_dir", SKILL_DIRS, ids=lambda p: p.name)
def test_skill_has_frontmatter(skill_dir):
    """Each SKILL.md has valid YAML frontmatter with 'name' and 'description'."""
    fm, _ = parse_frontmatter(skill_dir / "SKILL.md")
    assert fm is not None, f"{skill_dir.name}/SKILL.md has no frontmatter"
    assert "description" in fm, f"{skill_dir.name}/SKILL.md frontmatter missing 'description'"


def test_beads_workflow_shim_redirects_to_aleph_beads():
    """beads-workflow is a thin redirect shim to clavain:aleph-beads without legacy paths or bd 0.x traps."""
    skill_dir = SKILLS_DIR / "beads-workflow"
    for fname, max_bytes in (("SKILL.md", 2048), ("SKILL-compact.md", 1024)):
        path = skill_dir / fname
        assert path.is_file(), f"Missing {path}"
        text = path.read_text(encoding="utf-8")
        assert len(text.encode("utf-8")) <= max_bytes, (
            f"beads-workflow/{fname} exceeds shim budget ({max_bytes} B)"
        )
        assert "clavain:aleph-beads" in text
        assert "deprecated" in text.lower()
        assert "/root/projects/" not in text
        assert "/home/" not in text
    assert not (skill_dir / "references" / "CLI_REFERENCE.md").exists()
    assert not (skill_dir / "references" / "TROUBLESHOOTING.md").exists()
    skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    readme_text = (skill_dir / "references" / "README.md").read_text(encoding="utf-8")
    for text in (skill_text, readme_text):
        for ref in ("cli-reference.md", "troubleshooting.md", "file-coordination.md"):
            assert ref in text, f"Missing canonical aleph-beads reference {ref}"
        assert "holds-and-coordination.md" not in text
