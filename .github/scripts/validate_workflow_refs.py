from pathlib import Path

import yaml


def validate_workflow_references(root: Path) -> list[str]:
    """Return errors for malformed YAML and invalid local workflow calls."""
    errors = []
    workflows = root / ".github" / "workflows"
    for path in sorted(workflows.glob("*.y*ml")):
        try:
            # BaseLoader preserves the YAML key 'on' as a string.
            workflow = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        except yaml.YAMLError as error:
            errors.append(f"{path.name}: {error}")
            continue

        if not isinstance(workflow, dict):
            errors.append(f"{path.name}: expected a workflow mapping")
            continue

        jobs = workflow.get("jobs")
        if not isinstance(jobs, dict):
            errors.append(f"{path.name}: expected a jobs mapping")
            continue

        for job_id, job in jobs.items():
            if not isinstance(job, dict):
                errors.append(f"{path.name}: {job_id}: expected a job mapping")
                continue
            uses = job.get("uses", "")
            if not isinstance(uses, str) or not uses.startswith(("./", "$/")):
                continue
            target = root / uses[2:]
            if target.parent != workflows or not target.is_file():
                errors.append(f"{path.name}: {job_id}: invalid workflow reference {uses}")

    return errors


def main() -> int:
    errors = validate_workflow_references(Path.cwd())
    for error in errors:
        print(error)
    if not errors:
        print("All local workflow references are valid.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
