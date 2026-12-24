"""Checks that every factory here is valid and can improve itself.

Usage: python check.py (needs superqode, which brings PyYAML)
"""

import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
# Came before the rule that every factory improves itself.
EXCEPTIONS = {"ofr-dev"}
OWN = ("vishnumg", "open-industries")


def settings(file: Path) -> dict:
    """The front matter of a worker, a scorer or an automation."""
    if not file.is_file():
        return {}
    return yaml.safe_load(file.read_text().split("---\n")[1]) or {}


def names_itself(repositories: list | None, **also: object) -> bool:
    return any(
        (entry.get("owner"), entry.get("name")) == OWN
        and all(entry.get(key) == value for key, value in also.items())
        for entry in repositories or []
    )


def problems(factory: Path) -> list[str]:
    """What this factory lacks to improve itself."""
    about = yaml.safe_load((factory / "factory.yaml").read_text())
    stages = about["blueprint"]["stages"]
    workers = {file.parent.name: settings(file) for file in factory.glob("workers/*/worker.md")}
    found = []

    improvers = [
        name
        for name, worker in workers.items()
        if worker.get("x-past-tasks") is True and worker.get("x-comparisons") == "run"
    ]
    rounds = [name for name, stage in stages.items() if stage.get("worker") in improvers]
    if not rounds:
        return ["no stage whose worker has x-past-tasks: true and x-comparisons: run"]
    if not all(names_itself(workers[name].get("requiredRepos")) for name in improvers):
        found.append("the improve worker does not require this repository")
    if not names_itself(about.get("repositories"), deferred=True):
        found.append("factory.yaml does not list this repository as deferred")

    scorers = [settings(file) for file in factory.glob("scorers/*/scorer.md")]
    if not any(scorer.get("scopeMode") == "task" for scorer in scorers):
        found.append("no scorer judges the whole task (scopeMode: task)")

    scheduled = [settings(file) for file in factory.glob("automations/*/automation.md")]
    if not any(
        entry.get("stage") in rounds
        and any(trigger.get("provider") == "schedule" for trigger in entry.get("triggers") or [])
        for entry in scheduled
    ):
        found.append("no automation starts the improve stage on a schedule")

    for name in rounds:
        to = stages[name]["to"]
        following = [to] if isinstance(to, str) else [edge["stage"] for edge in to]
        judges = [
            stages[stage]["worker"]
            for stage in following
            if stage in stages
            and stages[stage]["worker"] not in improvers
            and workers[stages[stage]["worker"]].get("x-comparisons") == "read"
        ]
        if not judges:
            found.append(f"{name} does not lead to a reviewer with x-comparisons: read")
        for judge in judges:
            text = (factory / "workers" / judge / "worker.md").read_text()
            if f"git rev-parse <head commit>:{factory.name}`" not in text:
                found.append(f"{judge} does not check that {factory.name}/ is what was compared")
    return found


def main() -> int:
    failed = False
    for file in sorted(ROOT.glob("*/factory.yaml")):
        factory = file.parent
        command = [sys.executable, "-m", "superqode.ofs", "validate", str(factory)]
        done = subprocess.run(command, capture_output=True, text=True, check=False)
        found = [(done.stdout + done.stderr).strip()] if done.returncode else []
        if not found and factory.name not in EXCEPTIONS:
            found = problems(factory)
        print(f"{factory.name}: {'; '.join(found) or 'OK'}")
        failed = failed or bool(found)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
