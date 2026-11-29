"""Research plan structure, safe initialization and skill discovery contracts."""

import json
from pathlib import Path

import pytest

from research_template.cli import main
from research_template.research_agents import (
    check_agents,
    init_agents,
    list_profiles,
    plan_agents,
)
from research_template.study import StudyScaffoldError

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("profile", list_profiles())
def test_profiles_generate_ordered_plan_with_local_skills(profile):
    plan = plan_agents("Independent research question", profile, "descriptive")
    assert plan["mode"] == "PLAN_ONLY"
    assert plan["public_release"] == "BLOCKED"
    seen = set()
    for task in plan["tasks"]:
        assert task["id"] not in seen
        assert set(task["depends_on"]) <= seen
        seen.add(task["id"])
        skill = ROOT / ".agents" / "skills" / task["skill"]
        assert (skill / "SKILL.md").is_file()
        assert (skill / "agents" / "openai.yaml").is_file()
        assert not Path(task["draft_output"]).is_absolute()
    assert len(seen) == 8


def test_init_and_check_refuse_overwrite_and_modified_plan(tmp_path):
    root = tmp_path / "study"
    kwargs = dict(
        subject="Independent research question", profile="engineering",
        objective="inferential", analysis_unit="one observation",
    )
    init_agents(root, **kwargs)
    assert check_agents(root)["status"] == "PLAN_STRUCTURE_PASS"
    with pytest.raises(StudyScaffoldError):
        init_agents(root, **kwargs)
    path = root / "AGENT_PLAN.json"
    plan = json.loads(path.read_text())
    plan["public_release"] = "PASS"
    path.write_text(json.dumps(plan))
    assert check_agents(root)["status"] == "FAIL"


@pytest.mark.parametrize("subject", ["", "  ", "bad\nsubject", "x" * 121])
def test_invalid_subject(subject):
    with pytest.raises(StudyScaffoldError):
        plan_agents(subject, "general", "descriptive")


def test_qualitative_profile_does_not_prescribe_quantitative_model():
    with pytest.raises(StudyScaffoldError):
        plan_agents("Qualitative review", "qualitative", "predictive")


def test_redirected_handoff_fails(tmp_path):
    root = tmp_path / "study"
    init_agents(root, subject="Question", profile="general", objective="descriptive",
                analysis_unit="one source")
    brief = root / "AGENT_BRIEF.md"
    other = tmp_path / "other.md"
    brief.rename(other)
    brief.symlink_to(other)
    assert check_agents(root)["status"] == "FAIL"


def test_cli_plan_and_init(tmp_path, capsys):
    assert main(["agents", "plan", "--subject", "Question", "--objective", "descriptive"]) == 0
    assert json.loads(capsys.readouterr().out)["mode"] == "PLAN_ONLY"
    root = tmp_path / "study"
    assert main(["agents", "init", "--out", str(root), "--subject", "Question",
                 "--objective", "descriptive", "--analysis-unit", "one source"]) == 0
    assert json.loads(capsys.readouterr().out)["agent_execution"] == "NOT_RUN"
    assert main(["agents", "check", "--root", str(root)]) == 0
    assert json.loads(capsys.readouterr().out)["status"] == "PLAN_STRUCTURE_PASS"
