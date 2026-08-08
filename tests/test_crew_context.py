from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(REPO_ROOT / "crews"))

from _shared import runner  # noqa: E402


class CrewBasePathTests(unittest.TestCase):
    def test_base_is_the_checkout_the_runner_lives_in(self) -> None:
        # A $HOME-derived BASE silently binds every run to one machine's copy of the
        # repo — reading its knowledge files and writing reports into it.
        self.assertEqual(runner.BASE, REPO_ROOT)
        self.assertEqual(runner.KNOWLEDGE_DIR, REPO_ROOT / "knowledge")
        self.assertEqual(runner.REPORTS_DIR, REPO_ROOT / "reports")
        self.assertEqual(runner.REPOS_DIR, REPO_ROOT / "repos")

    def test_every_crew_entrypoint_resolves_base_without_home(self) -> None:
        crew_files = sorted((REPO_ROOT / "crews").glob("*/crew.py"))
        self.assertGreater(len(crew_files), 0)
        for crew_file in crew_files:
            with self.subTest(crew=crew_file.parent.name):
                source = crew_file.read_text(encoding="utf-8")
                self.assertNotIn("Path.home()", source)
                self.assertIn("Path(__file__).resolve().parent", source)

    def test_launcher_and_shell_scripts_resolve_base_without_home(self) -> None:
        self.assertNotIn(
            "Path.home()",
            (REPO_ROOT / "scripts" / "run_crew.py").read_text(encoding="utf-8"),
        )
        self.assertNotIn(
            "$HOME/Projects",
            (REPO_ROOT / "scripts" / "inventory_repos.sh").read_text(encoding="utf-8"),
        )


class RequireContextFilesTests(unittest.TestCase):
    def test_present_files_pass(self) -> None:
        runner.require_context_files([Path(__file__).resolve()])

    def test_missing_file_raises_and_names_every_offender(self) -> None:
        missing_one = REPO_ROOT / "knowledge" / "does-not-exist.md"
        missing_two = REPO_ROOT / "runbooks" / "also-missing.md"

        with self.assertRaises(runner.MissingContextError) as caught:
            runner.require_context_files([Path(__file__).resolve(), missing_one, missing_two])

        message = str(caught.exception)
        self.assertIn(str(missing_one), message)
        self.assertIn(str(missing_two), message)
        self.assertIn("2 configured file(s) missing", message)

    def test_missing_mirror_points_at_the_sync_script(self) -> None:
        with self.assertRaises(runner.MissingContextError) as caught:
            runner.require_context_files([runner.REPOS_DIR / "velopanel" / "nope.rs"])

        self.assertIn("scripts/sync_repos.sh", str(caught.exception))

    def test_a_directory_is_not_an_acceptable_context_file(self) -> None:
        with self.assertRaises(runner.MissingContextError):
            runner.require_context_files([REPO_ROOT / "knowledge"])

    def test_core_knowledge_files_shipped_in_the_repo_all_exist(self) -> None:
        # These are checked in, so with BASE resolved correctly they must always be
        # readable. If this fails the repo is missing context it claims to ship.
        for relative in (
            "knowledge/company/veloserve_context.md",
            "knowledge/repos/repos_inventory.md",
            "knowledge/architecture/repo_map.md",
            "knowledge/architecture/crew_routing.md",
            "knowledge/architecture/subdomains.md",
            "runbooks/crew_operating_model.md",
        ):
            with self.subTest(path=relative):
                self.assertTrue((REPO_ROOT / relative).is_file(), relative)


if __name__ == "__main__":
    unittest.main()
