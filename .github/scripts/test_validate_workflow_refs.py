import tempfile
import unittest
from pathlib import Path

from validate_workflow_refs import validate_workflow_references


class WorkflowReferenceTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.workflows = self.root / ".github" / "workflows"
        self.workflows.mkdir(parents=True)
        (self.workflows / "target.yaml").write_text(
            "on: workflow_call\njobs: {}\n", encoding="utf-8"
        )

    def write_caller(self, uses):
        (self.workflows / "caller.yaml").write_text(
            f"jobs:\n  test:\n    uses: {uses}\n", encoding="utf-8"
        )

    def test_valid_local_references(self):
        for prefix in ("./", "$/"):
            with self.subTest(prefix=prefix):
                self.write_caller(prefix + ".github/workflows/target.yaml")
                self.assertEqual(validate_workflow_references(self.root), [])

    def test_external_reference(self):
        self.write_caller("owner/repo/.github/workflows/test.yml@v1")
        self.assertEqual(validate_workflow_references(self.root), [])

    def test_missing_reference(self):
        self.write_caller("$/.github/workflows/missing.yaml")
        self.assertIn(
            "invalid workflow reference", validate_workflow_references(self.root)[0]
        )

    def test_wrong_directory(self):
        self.write_caller("./target.yaml")
        self.assertTrue(validate_workflow_references(self.root))

    def test_invalid_yaml(self):
        (self.workflows / "broken.yaml").write_text("jobs: [", encoding="utf-8")
        self.assertTrue(validate_workflow_references(self.root))

    def test_invalid_job(self):
        (self.workflows / "broken.yaml").write_text(
            "jobs: {test: null}", encoding="utf-8"
        )
        self.assertTrue(validate_workflow_references(self.root))


if __name__ == "__main__":
    unittest.main()
