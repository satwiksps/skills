"""Regression tests for repository checks and their CI diagnostics."""

from __future__ import annotations

import io
import os
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import check
import validate_repo


class RepositoryTests(unittest.TestCase):
    def test_failed_command_is_annotated_and_still_fails(self) -> None:
        output = io.StringIO()
        error = subprocess.CalledProcessError(1, ["python", "-m", "ruff", "check"])
        with (
            patch.dict(os.environ, {"GITHUB_ACTIONS": "true"}),
            patch.object(subprocess, "run", side_effect=error),
            redirect_stdout(output),
            self.assertRaises(subprocess.CalledProcessError),
        ):
            check.run("-m", "ruff", "check", cwd=check.SKILLS / "example")
        self.assertIn(
            "::error::python -m ruff check failed in skills/example (exit 1)", output.getvalue()
        )

    def test_invalid_yaml_is_reported_without_source_text(self) -> None:
        with self.assertRaises(ValueError) as caught:
            validate_repo.load_yaml(validate_repo.ROOT / "SKILL.md", "name: [private-content")
        self.assertEqual(str(caught.exception), "SKILL.md contains invalid YAML")

    def test_missing_license_and_private_files_are_reported_together(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skills = root / "skills"
            skills.mkdir()
            snapshot = root / "project-approved-plan-snapshot.md"
            snapshot.touch()
            with (
                patch.object(validate_repo, "ROOT", root),
                patch.object(validate_repo, "SKILLS", skills),
                patch.object(validate_repo, "publication_paths", return_value=[snapshot]),
            ):
                issues = validate_repo.repository_issues()
        self.assertIn("Missing required repository file: LICENSE", issues)
        self.assertIn(f"Private planning filename is present: {snapshot.name}", issues)
