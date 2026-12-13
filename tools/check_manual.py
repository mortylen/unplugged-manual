"""Local checker for Unplugged Manual 1.x developer manuals.

Requires Python 3.9+ and only the standard library. Exit code: 0 = no findings at the
threshold, 1 = findings, 2 = input or runtime error. Checking links and names does not
replace a person verifying the procedures.
"""
from __future__ import annotations

import argparse
from collections.abc import Iterator
import fnmatch
from pathlib import Path
import re
import sys
from urllib.parse import unquote

MAP = "<!-- unplugged:map -->"
CARD = "<!-- unplugged:card -->"
PLACEHOLDER = "{{UM:"
VERSION = re.compile(r"^<!-- Unplugged Manual v(\S+) -->[ \t]*$", re.M)
SEVERITY = {"HIGH": 0, "MEDIUM": 1, "INFO": 2}
CODE_EXT = {".cs", ".xaml", ".py", ".js", ".ts", ".tsx", ".java", ".go", ".rs", ".sql", ".ps1", ".c", ".cpp", ".h",
            ".st", ".vb", ".fs", ".kt", ".php", ".rb", ".csproj", ".props", ".json", ".xml", ".yaml", ".yml"}
FILE_EXT = CODE_EXT | {".targets", ".slnx", ".sln", ".config", ".md", ".png", ".ico", ".txt", ".sh", ".bat", ".toml", ".csv"}
DATA_EXT = {".json", ".xml", ".yaml", ".yml", ".config", ".toml", ".csv", ".txt"}
SPANS = re.compile(r"`([^`\n]+)`")
FENCES = re.compile(r"```.*?```|~~~.*?~~~", re.S)
COMMENTS = re.compile(r"<!--.*?-->", re.S)


class InputError(Exception):
    """Invalid argument or unreadable input, reported with exit code 2."""


def without_code(text: str) -> str:
    return COMMENTS.sub("", FENCES.sub("", text))


def with_card_markers(text: str) -> str:
    return COMMENTS.sub(lambda m: CARD if m[0] == CARD else "", FENCES.sub("", text))


def words(text: str) -> int:
    text = re.sub(r"^\|[-| :]+\|\s*$", " ", without_code(text), flags=re.M)
    return len(re.findall(r"\w[\w'’.-]*", text))


def anchors(text: str) -> dict[str, bool]:
    """Map each heading anchor to whether the heading starts a change card."""
    result: dict[str, bool] = {}
    pattern = rf"^(?:({re.escape(CARD)})\s+)?#{{1,6}} (.+)$"
    for marker, heading in re.findall(pattern, with_card_markers(text), re.M):
        slug = re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")
        anchor, n = slug, 0
        while anchor in result:
            n += 1
            anchor = f"{slug}-{n}"
        result[anchor] = bool(marker)
    return result


class Checker:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.manual = self.root / "docs" / "DEVELOPER.md"
        self.notes = self.manual.with_name("NOTES.md")
        self.problems: list[tuple[str, str, str]] = []
        self.texts: dict[Path, str] = {}
        self.ignore: list[str] = []

    def problem(self, severity: str, doc: Path, text: str) -> None:
        self.problems.append((severity, doc.relative_to(self.root).as_posix(), text))

    def read(self, path: Path) -> str:
        try:
            return path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeDecodeError) as error:
            raise InputError(f"cannot read {path}: {error}") from None

    def local_path(self, base: Path, name: str) -> Path:
        path = Path(name)
        if path.anchor or not (base / path).resolve().is_relative_to(self.root):
            raise InputError(f"path outside the project: {name} (in {base})")
        return base / path

    def local_links(self, doc: Path, body: str, *, include_images: bool = True) -> Iterator[tuple[str, Path, str]]:
        for image, target in re.findall(r"(!?)\[[^\]]*\]\(([^)\s]+)\)", SPANS.sub("", body)):
            if (image and not include_images) or target.startswith(("https:", "http:", "mailto:")):
                continue
            path, _, fragment = target.partition("#")
            dest = self.local_path(doc.parent, unquote(path)).resolve() if path else doc
            yield target, dest, unquote(fragment)

    def check_links(self, doc: Path, text: str) -> set[Path]:
        destinations = set()
        own = anchors(text)
        for target, dest, fragment in self.local_links(doc, without_code(text)):
            if not dest.exists():
                self.problem("HIGH", doc, f"broken link `{target}`")
                continue
            if fragment and dest.suffix.lower() == ".md":
                headings = own if dest == doc else anchors(self.read(dest))
                if fragment not in headings:
                    self.problem("HIGH", doc, f"missing anchor `{target}`")
                    continue
            if dest != doc or fragment:
                destinations.add(dest)
        return destinations

    def check_map(self, section: str) -> None:
        rows = []
        for line in without_code(section).lstrip().splitlines():
            if not line.startswith("|"):
                break
            rows.append(re.split(r"(?<!\\)\|", line[1:].rstrip().removesuffix("|")))
        if (len(rows) < 3 or len(rows[0]) != 3 or len(rows[1]) != 3
                or not all(re.fullmatch(r":?-+:?", cell.strip()) for cell in rows[1])):
            self.problem("HIGH", self.manual, "expected a three-column table with at least one data row after unplugged:map")
            return
        print(f"Functional map: {len(rows) - 2} row(s) (judge the completeness of the areas manually)")
        targets: set[tuple[Path, str]] = set()
        unanchored: dict[Path, list[int]] = {}
        for number, cells in enumerate(rows[2:], 1):
            label = f"functional map, row {number}"
            if len(cells) != 3 or not all(cell.strip() for cell in cells):
                self.problem("HIGH", self.manual, f"{label}: fill in the functional area, responsibility and entry point")
                continue
            if not any(token.strip() for token in SPANS.findall(cells[2])):
                self.problem("HIGH", self.manual, f"{label}: give the entry point in backticks in the third column")
            row = {(dest, fragment) for _, dest, fragment in self.local_links(self.manual, cells[2], include_images=False)
                   if dest.is_file() and dest != self.notes and (dest != self.manual or fragment)}
            if not row:
                self.problem("HIGH", self.manual, f"{label}: add a local link to a card, decision or implementation")
            targets.update(row)
            for dest, fragment in row:
                if not fragment and dest.suffix.lower() == ".md":
                    unanchored.setdefault(dest, []).append(number)

        for dest, numbers in sorted(unanchored.items()):
            if len(anchors(self.read(dest))) > 1:
                where = ", ".join(map(str, numbers))
                self.problem("MEDIUM", self.manual, f"functional map, rows {where}: link to a specific heading in `{dest.name}`")

        found_card = False
        for doc, content in self.texts.items():
            if re.search(rf"^{re.escape(CARD)}[ \t]*$(?!\s*#{{1,6}} +\S)", with_card_markers(content), re.M):
                self.problem("HIGH", doc, "unplugged:card is not followed by the card heading")
            for anchor, card in anchors(content).items():
                if not card:
                    continue
                found_card = True
                if (doc, anchor) not in targets:
                    path = "" if doc == self.manual else doc.relative_to(self.manual.parent).as_posix()
                    self.problem("HIGH", self.manual, f"functional map: missing a direct link to the card `{path}#{anchor}`")
        if not found_card:
            self.problem("INFO", self.manual, "no marked card found; check direct links to cards manually")

    def check_reference(self, doc: Path, token: str) -> None:
        if any(fnmatch.fnmatch(token, pattern) for pattern in self.ignore):
            return
        path, _, symbol = token.partition("#")
        if not re.fullmatch(r"[\w./-]+", path) or token.startswith(("http", "-")):
            return
        suffix = Path(path).suffix.lower()
        if suffix in DATA_EXT:
            # Tolerate `config.json#Limit > 0` written inside the backticks: check only the key.
            expression = re.fullmatch(r"([\w.-]+)\s*(?:[!<>=]=|[=:<>])\s*\S.*", symbol)
            if expression:
                symbol = expression[1]
        if "/" not in path and suffix not in FILE_EXT and not symbol:
            return
        dest = self.local_path(self.root, path)
        if not dest.exists() or (path.endswith("/") and not dest.is_dir()):
            if not symbol and "/" not in path and suffix in DATA_EXT:
                self.problem("INFO", doc, f'ambiguous name `{path}`: use `./{path}` for a file in the root, `"{path}"` for a runtime name')
                return
            message = f"path `{path}` not found in the project"
            if not symbol and "/" not in path:
                message += "; give the path from the root and put literal runtime names in double quotes"
            self.problem("HIGH" if symbol else "MEDIUM", doc, message)
        elif symbol:
            name = symbol if suffix == ".json" else symbol.split(".")[-1]
            pattern = rf'"{re.escape(name)}"\s*:' if suffix == ".json" else rf"\b{re.escape(name)}\b"
            if not dest.is_file() or not re.search(pattern, self.read(dest)):
                self.problem("HIGH", doc, f"symbol `{name}` not found in `{path}`")

    def run(self, compare: Path | None = None) -> None:
        ignore_file = self.root / ".unplugged" / "ignore.txt"
        if ignore_file.is_file():
            self.ignore = [line.strip() for line in self.read(ignore_file).splitlines()
                           if line.strip() and not line.lstrip().startswith("#")]

        manual = self.read(self.manual)
        links = self.check_links(self.manual, manual)
        self.texts = {self.manual: manual}
        for dest in sorted(links):
            if dest.parent == self.manual.parent / "dev" and dest.suffix.lower() == ".md" and dest.is_file():
                self.texts[dest] = self.read(dest)
                self.check_links(dest, self.texts[dest])

        outside_fences = FENCES.sub("", manual)
        versions = VERSION.findall(outside_fences)
        unsupported = [v for v in versions if not re.fullmatch(r"1\.\d+", v)]
        if unsupported:
            raise InputError(f"unsupported format version v{unsupported[0]}; this checker supports Unplugged Manual 1.x")
        if not versions:
            self.problem("MEDIUM", self.manual, "add the version marker <!-- Unplugged Manual v1.0 --> on its own line")

        sections = re.split(rf"^{re.escape(MAP)}[ \t]*$", outside_fences, flags=re.M)
        if len(sections) > 2:
            self.problem("HIGH", self.manual, "keep only one table marked unplugged:map in the main manual")
        elif len(sections) == 2:
            self.check_map(sections[1])
        else:
            self.problem("HIGH", self.manual, "the functional map marked unplugged:map is missing")

        for doc, text in self.texts.items():
            for token in sorted(set(SPANS.findall(without_code(text)))):
                self.check_reference(doc, token)
            fields = COMMENTS.sub("", text).count(PLACEHOLDER)
            if fields:
                self.problem("HIGH", doc, f"{fields} unfilled field(s) " + "{{UM:…}}")

        if self.notes in links:
            notes = self.read(self.notes)
            self.check_links(self.notes, notes)
            dates = sorted(re.findall(r"^## (\d{4}-\d{2}-\d{2})", without_code(notes), re.M))
            if dates:
                self.problem("INFO", self.notes, f"dated notes: {len(dates)}, oldest {dates[0]}")

        if compare:
            if compare.resolve() in self.texts:
                raise InputError("the compared document must not be part of the checked manual")
            original = set(SPANS.findall(without_code(self.read(compare))))
            current = {s for t in self.texts.values() for s in SPANS.findall(without_code(t))}
            missing = sorted(original - current)
            print(f"Comparing expressions (not meaning): originally {len(original)}, missing {len(missing)}:")
            for token in missing:
                print("   ", token)

    def report(self, fail_on: str) -> int:
        print(f"Manual: {sum(words(t) for t in self.texts.values())} words, checked parts: {len(self.texts)}")
        for severity, where, message in sorted(self.problems, key=lambda p: (SEVERITY[p[0]], p[1], p[2])):
            print(f"[{severity}] {where}: {message}")
        counts = {s: sum(1 for p in self.problems if p[0] == s) for s in SEVERITY}
        print("Summary:", ", ".join(f"{k} {v}" for k, v in counts.items()))
        threshold = SEVERITY[fail_on.upper()]
        return 1 if any(SEVERITY[p[0]] <= threshold for p in self.problems) else 0


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root", nargs="?", type=Path, default=Path("."),
                        help="project root containing docs/DEVELOPER.md (default: current working directory)")
    parser.add_argument("--compare", type=Path, metavar="FILE",
                        help="original document outside the checked manual; lists backticked expressions it lost")
    parser.add_argument("--fail-on", default="high", choices=["high", "medium"],
                        help="lowest severity that makes the exit code 1 (default: high); INFO never does")
    args = parser.parse_args(argv)
    checker = Checker(args.root)
    try:
        checker.run(args.compare)
    except InputError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return checker.report(args.fail_on)


if __name__ == "__main__":
    sys.exit(main())
