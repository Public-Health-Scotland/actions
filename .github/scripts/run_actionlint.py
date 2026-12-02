"""Temporary compatibility shim for Actionlint's unsupported $/ references."""

import re
import shutil
import subprocess
import tempfile
from pathlib import Path


def main() -> int:
    # Keep the actual workflow files unchanged. Zizmor audits the originals.
    # Remove this shim once Actionlint supports self-repository references.
    # https://github.com/rhysd/actionlint/issues/760
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        workflows = root / ".github" / "workflows"
        shutil.copytree(".github/workflows", workflows)
        subprocess.run(["git", "init", "--quiet"], cwd=root, check=True)  # noqa: S603, S607
        for path in workflows.glob("*.y*ml"):
            text = path.read_text(encoding="utf-8")
            text = re.sub(
                r"(?m)^(\s*uses:\s*['\"]?)\$/\.github/workflows/",
                r"\1./.github/workflows/",
                text,
            )
            path.write_text(text, encoding="utf-8")
        return subprocess.run(  # noqa: S603
            ["actionlint", "-color"],  # noqa: S607
            cwd=root,
            check=False,
        ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
