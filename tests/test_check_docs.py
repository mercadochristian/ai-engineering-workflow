"""Exercise the documentation checker's CLI against disposable repositories."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "check_docs.py"


class DocumentationCheckerTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="workflow-doc-check-")
        self.addCleanup(temporary.cleanup)
        self.scratch = Path(temporary.name)
        self.root = self.scratch / "repository"
        self.root.mkdir()
        self.script = self.root / "scripts" / "check_docs.py"
        self.script.parent.mkdir()
        self.script.write_bytes(CHECKER.read_bytes())

    def write(self, relative, content):
        target = self.root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def run_checker(self, cwd=None):
        return subprocess.run(
            [sys.executable, "-B", str(self.script)],
            cwd=self.root if cwd is None else cwd,
            capture_output=True,
            text=True,
            timeout=10,
        )

    def assert_rejected(self, result, diagnostic):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(diagnostic, result.stderr)
        self.assertNotIn("PASS:", result.stdout)

    def test_valid_links_resolve_from_document_and_decode_spaces(self):
        self.write("docs/guide.md", "[Reference](../reference%20notes.md#details)\n")
        self.write("reference notes.md", "# Details\n")
        result = self.run_checker()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("PASS:", result.stdout)
        self.assertEqual(result.stderr, "")

    def test_external_urls_and_page_fragments_need_no_local_target(self):
        self.write(
            "README.md",
            "[External](https://example.invalid/unavailable)\n[Top](#top)\n",
        )
        result = self.run_checker()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_link_and_image_targets_are_rejected(self):
        for link in ("[Guide](missing.md)", "![Diagram](missing.svg)"):
            with self.subTest(link=link):
                self.write("README.md", link + "\n")
                self.assert_rejected(self.run_checker(), "README.md: missing link target:")

    def test_existing_target_outside_repository_is_rejected(self):
        (self.scratch / "outside.md").write_text("# Outside\n", encoding="utf-8")
        self.write("README.md", "[Outside](../outside.md)\n")
        self.assert_rejected(self.run_checker(), "README.md: link leaves repository:")

    def test_formatting_errors_are_reported_together(self):
        self.write("README.md", "# Title \nNo final newline")
        result = self.run_checker()
        self.assert_rejected(result, "README.md: missing final newline")
        self.assertIn("README.md:1: trailing whitespace", result.stderr)

    def test_git_metadata_is_excluded(self):
        self.write("README.md", "# Valid\n")
        self.write(".git/ignored.md", "[Missing](absent.md)")
        result = self.run_checker()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("in 1 Markdown files", result.stdout)

    def test_cli_checks_repository_even_when_launched_elsewhere(self):
        self.write("README.md", "[Missing](absent.md)\n")
        self.assert_rejected(
            self.run_checker(cwd=self.scratch), "README.md: missing link target:"
        )


if __name__ == "__main__":
    unittest.main()
