import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "tools" / "check_manual.py"
VERSION = "<!-- Unplugged Manual v1.0 -->\n"
MAP = "<!-- unplugged:map -->\n\n| Area | Responsibility | Entry point |\n|---|---|---|\n"
ROW = "| Export | Writes rows | `write_rows` · [Change](#change) |\n"
BODY = "\n## Change\n\n"
MANUAL = VERSION + MAP + ROW + BODY


class ManualCheckTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.docs = self.root / "docs"
        self.docs.mkdir()
        self.manual = self.docs / "DEVELOPER.md"

    def check(self, expected, *args, fail_on="medium"):
        run = subprocess.run(
            [sys.executable, str(CHECKER), "--fail-on", fail_on, *args],
            cwd=self.root, capture_output=True, encoding="utf-8",
        )
        output = run.stdout + run.stderr
        self.assertEqual(run.returncode, expected, output)
        self.assertNotIn("Traceback", output)
        return output

    def test_checks_working_directory_unless_a_project_is_given(self):
        self.manual.write_text(MANUAL, encoding="utf-8")
        other = self.root / "other project"
        (other / "docs").mkdir(parents=True)
        (other / "docs" / "DEVELOPER.md").write_text(MANUAL + "`src/missing.py`", encoding="utf-8")
        self.check(0)
        self.assertIn("src/missing.py", self.check(1, str(other)))

    def test_filled_templates_pass_and_note_links_are_checked(self):
        template = ROOT / ".unplugged" / "templates" / "docs"
        notes = self.docs / "NOTES.md"
        notes.write_bytes((template / notes.name).read_bytes())
        text = (template / self.manual.name).read_text(encoding="utf-8")
        self.manual.write_text(re.sub(r"\{\{UM:.*?\}\}", "value", text), encoding="utf-8")
        self.check(0)
        notes.write_text("[Back](DEVELOPER.md#missing)", encoding="utf-8")
        self.assertIn("#missing", self.check(1))

    def test_bundled_example_passes(self):
        output = self.check(0, str(ROOT / "examples" / "meter-export"))
        self.assertNotIn("[MEDIUM]", output)

    def test_unfilled_field_is_not_hidden_by_a_code_fence(self):
        self.manual.write_text(MANUAL + "```sh\n{{UM:command}}\n```", encoding="utf-8")
        self.assertIn("{{UM:", self.check(1))

    def test_version_marker_is_required_outside_code_and_must_be_1x(self):
        self.manual.write_text(MAP + ROW + BODY, encoding="utf-8")
        self.check(0, fail_on="high")
        self.assertIn("version marker", self.check(1))
        self.manual.write_text("```md\n" + VERSION + "```\n" + MAP + ROW + BODY, encoding="utf-8")
        self.assertIn("version marker", self.check(1))
        self.manual.write_text(VERSION.replace("v1.0", "v1.3") + MAP + ROW + BODY, encoding="utf-8")
        self.check(0)
        self.manual.write_text(VERSION.replace("v1.0", "v2.0") + MAP + ROW + BODY, encoding="utf-8")
        self.assertIn("v2.0", self.check(2))

    def test_map_is_required_outside_code_and_needs_rows(self):
        self.manual.write_text(VERSION + BODY, encoding="utf-8")
        self.assertIn("unplugged:map", self.check(1))
        self.manual.write_text(VERSION + "```md\n" + MAP + ROW + "```\n" + BODY, encoding="utf-8")
        self.assertIn("unplugged:map", self.check(1))
        self.manual.write_text(VERSION + MAP + BODY, encoding="utf-8")
        self.assertIn("three-column", self.check(1))
        self.manual.write_text(VERSION + MAP + ROW + "\n" + MAP + ROW + BODY, encoding="utf-8")
        self.assertIn("only one table", self.check(1))

    def test_each_map_row_needs_an_entry_point_and_a_local_link(self):
        (self.docs / "NOTES.md").write_text("", encoding="utf-8")
        for responsibility, target in [
            ("", "`limit` [Change](#change)"),
            ("Limit", "[Change](#change)"),
            ("Limit", "`MaxSize`"),
            ("Limit", "`MaxSize` [Online](https://example.org)"),
            ("Limit", "`MaxSize` [Back](DEVELOPER.md)"),
            ("Limit", "`MaxSize` [Notes](NOTES.md)"),
            ("Limit", "`MaxSize` <!-- [Change](#change) -->"),
            ("Limit", "`MaxSize` ![Image](#change)"),
        ]:
            with self.subTest(responsibility=responsibility, target=target):
                row = f"| File count | {responsibility} | {target} |\n"
                self.manual.write_text(VERSION + MAP + ROW + row + BODY, encoding="utf-8")
                self.assertIn("row 2", self.check(1))

    def test_map_uses_the_marked_table_and_checks_offline_sources(self):
        (self.root / "src").mkdir()
        (self.root / "src" / "config.json").write_text('{"MaxSize": 1}', encoding="utf-8")
        (self.docs / "old.md").write_text("## Limits\n", encoding="utf-8")
        before = "| Version | Date |\n|---|---|\n| 1 | today |\n\n"
        row = '| File count | `"config.json"` | [Limits](old.md#limits) `src/config.json#MaxSize` |\n'
        self.manual.write_text(VERSION + before + MAP + row + BODY, encoding="utf-8")
        self.assertIn("1 row(s)", self.check(0))
        (self.root / "src" / "config.json").unlink()
        self.assertIn("src/config.json", self.check(1))

    def test_entry_point_symbols_must_exist_in_the_named_file(self):
        (self.root / "export.py").write_text("def sort_csv(): pass\ndef merge_csv(): pass\n", encoding="utf-8")
        table = (VERSION + MAP + "| Sorting | Orders records | `sort_csv` [Sort](#sort) |\n"
                 "| Merging | Combines `CSV` files | [Merge](#merge) ")
        body = " |\n\n<!-- unplugged:card -->\n## Sort\n`./export.py#sort_csv`\n## Merge\n"
        self.manual.write_text(table + body, encoding="utf-8")
        self.assertIn("row 2", self.check(1))
        self.manual.write_text(table + "`./export.py#merge_csv`" + body, encoding="utf-8")
        self.check(0)
        self.manual.write_text(table + "`./export.py#missing`" + body, encoding="utf-8")
        self.assertIn("`missing`", self.check(1))

    def test_each_card_needs_a_direct_map_link_including_split_chapters(self):
        parts = self.docs / "dev"
        parts.mkdir()
        (parts / "jobs.md").write_text("<!-- unplugged:card -->\n## Café batch\n", encoding="utf-8")
        row = "| Export | Profile | `export` [Export](#export) |\n"
        body = ("\n<!-- unplugged:card -->\n## Export\n[Other procedure](dev/jobs.md#café-batch)\n"
                "```md\n<!-- unplugged:card -->\n## Pattern\n```\n")
        self.manual.write_text(VERSION + MAP + row + body, encoding="utf-8")
        self.assertIn("jobs.md#café-batch", self.check(1))
        second = "| Transfer | Scheduler | `jobs` [Batch](dev/jobs.md#caf%C3%A9-batch) |\n"
        self.manual.write_text(VERSION + MAP + row + second + body, encoding="utf-8")
        self.check(0)

    def test_link_to_the_start_of_a_guide_with_several_headings_is_too_vague(self):
        (self.docs / "guide.md").write_text("# Guide\n## Format\n", encoding="utf-8")
        row = "| CSV | Format | `format` [Guide](guide.md) |\n"
        self.manual.write_text(VERSION + MAP + row + BODY, encoding="utf-8")
        self.assertIn("guide.md", self.check(1))
        self.check(0, fail_on="high")
        row = "| CSV | Format | `format` [Guide](guide.md#format) |\n"
        self.manual.write_text(VERSION + MAP + row + BODY, encoding="utf-8")
        self.check(0)

    def test_card_needs_a_heading_and_a_map_link(self):
        self.manual.write_text(MANUAL + "<!-- unplugged:card -->\nExport\n", encoding="utf-8")
        self.assertIn("not followed by the card heading", self.check(1))
        self.manual.write_text(MANUAL + "<!-- unplugged:card -->\n## Export\n", encoding="utf-8")
        self.assertIn("#export", self.check(1))

    def test_configuration_expressions_check_the_key_not_the_value(self):
        (self.root / "config.json").write_text('{"Limit": 50, "Label": "Missing"}', encoding="utf-8")
        text = MANUAL + "`config.json#Limit > 0` `config.json#Limit: 0` `config.json#Limit=1.5`"
        self.manual.write_text(text, encoding="utf-8")
        self.check(0)
        self.manual.write_text(text + " `config.json#Missing=50` `absent.json#Limit > 0`", encoding="utf-8")
        result = self.check(1)
        self.assertIn("`Missing`", result)
        self.assertIn("absent.json", result)

    def test_runtime_names_do_not_mask_missing_project_files(self):
        text = MANUAL + '`export_2026-01-01.csv` `config.json` `"output/report.csv"`'
        self.manual.write_text(text, encoding="utf-8")
        result = self.check(0)
        self.assertIn("export_2026-01-01.csv", result)
        self.assertIn("config.json", result)
        self.assertNotIn("output/report.csv", result)
        self.manual.write_text(text + " `./config.json` `data/input.csv` `lost.cs` [input](missing.csv)", encoding="utf-8")
        result = self.check(1)
        for name in ("./config.json", "data/input.csv", "lost.cs", "missing.csv"):
            self.assertIn(f"`{name}`", result)

    def test_ignore_file_skips_matching_expressions(self):
        self.manual.write_text(MANUAL + "`generated/report.py`", encoding="utf-8")
        self.check(1)
        (self.root / ".unplugged").mkdir()
        (self.root / ".unplugged" / "ignore.txt").write_text("# generated at build time\ngenerated/*\n", encoding="utf-8")
        self.check(0)

    def test_only_linked_chapters_are_checked_and_never_compared_with_themselves(self):
        parts = self.docs / "dev"
        parts.mkdir()
        old = parts / "old.md"
        old.write_text("[old](absent.md) `oldKey`", encoding="utf-8")
        card = parts / "export.md"
        card.write_text("## Export\n\n`oldKey2`", encoding="utf-8")
        self.manual.write_text(MANUAL + "[Detail](dev/export.md#export)", encoding="utf-8")
        self.assertIn("missing 1", self.check(0, "--compare", str(old)))
        self.check(2, "--compare", str(card))
        card.write_text("## Export\n\n[columns](missing.md)", encoding="utf-8")
        self.assertIn("missing.md", self.check(1))

    def test_symbols_need_the_specified_file(self):
        (self.root / "src").mkdir()
        self.manual.write_text(MANUAL + "`src/main.rs#export`", encoding="utf-8")
        (self.root / "main.rs").write_text("fn export() {}", encoding="utf-8")
        self.assertIn("src/main.rs", self.check(1))
        source = self.root / "src" / "main.rs"
        source.write_text("fn other() {}", encoding="utf-8")
        self.assertIn("export", self.check(1))
        source.write_text("fn export() {}", encoding="utf-8")
        self.check(0)

    def test_bad_input_is_not_a_finding(self):
        self.check(2)
        self.manual.write_bytes(b"\xff")
        self.check(2)
        self.manual.write_text(MANUAL, encoding="utf-8")
        self.check(2, "--compare", "missing.md")
        self.manual.write_text(MANUAL + "[Elsewhere](../../outside.md)", encoding="utf-8")
        self.assertIn("outside the project", self.check(2))


if __name__ == "__main__":
    unittest.main()
