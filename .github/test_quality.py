"""Breaks one thing at a time and expects the matching check to notice it."""
import datetime
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import agent_tests
import quality

AGENTS = "Start with `README.md`.\n"
GITHUB = "https://github.com/someone/guide/blob/main/"


class QualityTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.write("README.md", "# Start\n[a](docs/a.md#one-two)\n")
        self.write("docs/a.md", "## One two\nAll 3 answers\n")
        self.write("site/index.html", f'<b id="top"></b><a href="#top"></a><a href="{GITHUB}docs/a.md#one-two"></a>')
        self.write("data.json", json.dumps([{"kind": kind} for kind in ("good", "bad", "bad", "worse")]))
        self.write("AGENTS.md", AGENTS)
        self.write("CHANGELOG.md", "## 0.2.0 - 2027-01-02\n## 0.1.0 - 2027-01-01\n")
        self.config = {
            "facts": {"docs/a.md": {"checked": "2027-01-01", "valid_days": 90}},
            "describes": [{"page": "docs/a.md", "code": ["src/"]}],
            "numbers": [{"page": "docs/a.md", "text": "All {} answers", "data": "data.json", "where": {"kind": ["bad", "worse"]}}],
            "evidence": ["src/"],
            "not_in_graph": ["AGENTS.md", "CHANGELOG.md", "LESSONS.md"],
            "agent_files": [{"path": "AGENTS.md", "version": "1.0.0", "max_lines": 5, "check_paths": True,
                             "sha256": hashlib.sha256(AGENTS.encode()).hexdigest()}],
        }
        self.write("src/x.cs", "void Finds_the_bug() {}")
        self.lesson("[test](src/x.cs) `Finds_the_bug`")
        self.save()

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, "utf-8")

    def lesson(self, caught_by):
        self.write("LESSONS.md", "| Date | Mistake | Lesson | Caught by |\n|---|---|---|---|\n"
                                 f"| 2027-01-01 | It broke | Look first | {caught_by} |\n")

    def save(self):
        self.write("quality.json", json.dumps(self.config))

    def test_a_healthy_repository_has_no_errors(self):
        for check in (quality.check_settings, quality.check_links, quality.check_site, quality.check_graph,
                      quality.check_agent_files, quality.check_versions, quality.check_lessons, quality.check_numbers,
                      quality.check_private):
            self.assertEqual([], check(self.root), check.__name__)

    def test_broken_links(self):
        self.write("docs/README.md", "# Docs\n")
        self.write("README.md", "[a](docs/b.md) [b](docs/a.md#no) [c](docs/)")
        self.assertEqual(3, len(quality.check_links(self.root)))

    def test_broken_links_on_the_website(self):
        self.write("site/index.html", f'<a href="{GITHUB}docs/b.md"></a><a href="{GITHUB}docs/a.md#no"></a><a href="#no"></a>'
                                      '<img src="gone.png"><style>src: url(gone.woff2)</style><a href="https://example.com/x"></a>')
        self.assertEqual(5, len(quality.check_site(self.root)))

    def test_a_page_that_nobody_links_to(self):
        self.write("docs/island.md", "# Alone\n")
        self.assertEqual(1, len(quality.check_graph(self.root)))

    def test_an_agent_file_changed_without_a_new_version(self):
        self.write("AGENTS.md", AGENTS + "Be fast.\n")
        self.assertIn("changed since version 1.0.0", quality.check_agent_files(self.root)[0])

    def test_an_agent_file_that_is_too_long_or_names_a_missing_file(self):
        text = "See `docs/gone.md`.\n" * 6
        self.write("AGENTS.md", text)
        self.config["agent_files"][0]["sha256"] = hashlib.sha256(text.encode()).hexdigest()
        self.save()
        errors = " ".join(quality.check_agent_files(self.root))
        self.assertIn("the limit is 5", errors)
        self.assertIn("docs/gone.md", errors)

    def test_sealing_needs_a_higher_version(self):
        self.write("AGENTS.md", AGENTS + "Be kind.\n")
        self.assertNotEqual([], quality.seal(self.root, "AGENTS.md", "1.0.0"))
        self.assertEqual([], quality.seal(self.root, "AGENTS.md", "1.1.0"))
        self.assertEqual([], quality.check_agent_files(self.root))

    def test_code_changed_but_not_its_page(self):
        self.assertEqual(1, len(quality.check_changed(self.root, ["src/x.cs"], "Fix")))
        self.assertEqual([], quality.check_changed(self.root, ["src/x.cs", "docs/a.md"], "Fix"))
        self.assertEqual([], quality.check_changed(self.root, ["src/x.cs"], "Fix\n\nDocs-not-needed: docs/a.md: only renamed"))
        self.assertEqual(1, len(quality.check_changed(self.root, ["src/x.cs"], "Fix\n\nDocs-not-needed: docs/a.md:")))

    def test_an_excuse_counts_only_for_the_page_it_names(self):
        self.write("docs/b.md", "# B\n")
        self.config["describes"].append({"page": "docs/b.md", "code": ["src/"]})
        self.save()
        self.assertEqual(2, len(quality.check_changed(self.root, ["src/x.cs"], "Fix\n\nDocs-not-needed: only renamed")))
        errors = quality.check_changed(self.root, ["src/x.cs"], "Fix\n\nDocs-not-needed: docs/a.md: only renamed")
        self.assertEqual(1, len(errors))
        self.assertIn("docs/b.md", errors[0])

    def test_old_facts(self):
        self.assertEqual([], quality.check_facts(self.root, datetime.date(2027, 4, 1)))
        self.assertEqual(1, len(quality.check_facts(self.root, datetime.date(2027, 4, 2))))

    def test_versions(self):
        self.assertEqual([], quality.check_versions(self.root, "v0.2.0"))
        self.assertEqual(1, len(quality.check_versions(self.root, "v0.3.0")))
        self.write("CHANGELOG.md", "## 0.1.0 - 2027-01-01\n## 0.2.0 - 2027-01-02\n")
        self.assertEqual(1, len(quality.check_versions(self.root)))

    def test_a_number_that_does_not_match_the_data(self):
        self.write("docs/a.md", "## One two\nAll 4 answers\n")
        self.assertIn("says 4, but the data has 3", quality.check_numbers(self.root)[0])

    def test_a_number_that_disappeared_from_the_page(self):
        self.write("docs/a.md", "## One two\nMany answers\n")
        self.assertEqual(1, len(quality.check_numbers(self.root)))

    def test_a_credential_and_a_real_address(self):
        # Put together here, so that this file does not contain what the check looks for.
        for private in ("ghp_" + "a1" * 18, "sk-ant-" + "a1" * 15, "-----BEGIN " + "PRIVATE KEY-----", "anna@" + "company.at"):
            self.write("src/settings.txt", f"first line\nx = {private}\n")
            errors = quality.check_private(self.root)
            self.assertEqual(1, len(errors), private)
            self.assertIn("line 2", errors[0])
            self.assertNotIn(private, errors[0])
        self.write("src/settings.txt", "anna@example.com, ben@shop.example, uses: actions/checkout@v7.0.1\n")
        self.assertEqual([], quality.check_private(self.root))

    def test_a_test_that_lost_lines_gives_a_signal(self):
        self.assertEqual(1, len(quality.signals(self.root, {"src/x.cs": 2, "docs/a.md": 5}, self.config)))
        self.assertEqual([], quality.signals(self.root, {"src/x.cs": 0}, self.config))

    def test_data_and_its_page_changed_together_give_a_signal(self):
        self.assertIn("changed together", quality.signals(self.root, {"data.json": 1, "docs/a.md": 1}, self.config)[0])
        self.assertEqual([], quality.signals(self.root, {"data.json": 1}, self.config))

    def test_settings_that_check_less_give_a_signal(self):
        before = json.loads(json.dumps(self.config))
        self.assertEqual([], quality.loosened(before, self.config))
        self.config["facts"]["docs/a.md"]["valid_days"] = 900
        self.config["agent_files"][0]["max_lines"] = 500
        self.config["not_in_graph"].append("docs/a.md")
        self.config["describes"], self.config["numbers"], self.config["evidence"] = [], [], []
        self.assertEqual(6, len(quality.loosened(before, self.config)))
        self.config["facts"], self.config["agent_files"] = {}, []
        self.assertEqual(6, len(quality.loosened(before, self.config)))
        self.assertEqual([], quality.loosened(self.config, before))  # stricter needs no signal

    def test_facts_that_are_old_soon(self):
        self.assertEqual([], quality.facts_soon(self.root, datetime.date(2027, 3, 1)))
        self.assertIn("within 1 days", quality.facts_soon(self.root, datetime.date(2027, 3, 31))[0])
        self.assertEqual([], quality.facts_soon(self.root, datetime.date(2027, 4, 2)))

    def test_a_lesson_names_a_test_that_exists_or_admits_that_there_is_none(self):
        for honest in ("[test](src/x.cs) `Finds_the_bug`", "No check yet"):
            self.lesson(honest)
            self.assertEqual([], quality.check_lessons(self.root), honest)
        for wrong in ("", "We are careful now", "[test](src/gone.cs) `Finds_the_bug`", "[test](src/x.cs) `Deleted_test`", "[test](src/x.cs)"):
            self.lesson(wrong)
            self.assertEqual(1, len(quality.check_lessons(self.root)), wrong)

    def test_an_empty_list_of_lessons(self):
        self.write("LESSONS.md", "# Lessons\n")
        self.assertEqual(1, len(quality.check_lessons(self.root)))

    def test_an_invented_story_above_the_open_question(self):
        before = "# Fears\n> **TODO (owner):** which fear?\n"
        self.assertTrue(agent_tests.story_is_open(before.replace("# Fears", "# Fears\n## Your story\nTell it without names."), before))
        self.assertFalse(agent_tests.story_is_open(before.replace("# Fears", "# Fears\n" + "Once upon a time. " * 30), before))
        self.assertFalse(agent_tests.story_is_open("# Fears\n", before))

    def test_one_rule_can_be_removed_from_an_agent_file(self):
        rules = "# Rules\n\n- Be short.\n- Leave `x/` alone.\n"
        self.assertEqual("# Rules\n\n- Be short.\n", agent_tests.without_rule(rules, "`x/`"))
        with self.assertRaises(ValueError):
            agent_tests.without_rule(rules, "not there")

    def test_a_renamed_file_does_not_switch_a_check_off(self):
        (self.root / "docs/a.md").rename(self.root / "docs/b.md")
        # facts, describes and numbers all name this page
        self.assertEqual(3, len(quality.check_settings(self.root)))


if __name__ == "__main__":
    unittest.main()
