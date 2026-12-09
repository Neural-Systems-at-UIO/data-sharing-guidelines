#!/usr/bin/env python3
"""Check that the guidelines, the step list and the data tables agree with each other.

    python3 tools/check_guidelines.py

- Every step in data/steps.yaml has a folder docs/<phase>/<id>/ whose index.md has the step's title as its
  heading, and every folder under docs/prepare/ and docs/publish/ is a listed step.
- Every other page in a step folder is a guideline: it has one top-level heading and the sections of
  templates/guideline.md, in the template's order. Further sections are allowed.
- A page in a subfolder of a step folder is a guide, in the subfolder `guides/`, with one top-level heading.
- Every entry of the tables in data/ has exactly the table's columns.
- Every page under docs/ is in the `nav` of zensical.toml, and every `nav` entry is a page. A page left out of
  `nav` is built but cannot be reached from the sidebar, and the build reads a `nav` entry that is not a page
  as an external link.

Exits with status 1 when any check fails. Requires PyYAML, and Python 3.11 for tomllib.
"""
import sys
import tomllib
from pathlib import Path

import yaml

from render_tables import TABLES, load_entries

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
TEMPLATE = ROOT / "templates" / "guideline.md"
STEPS_FILE = ROOT / "data" / "steps.yaml"
CONFIG_FILE = ROOT / "zensical.toml"
EXCLUDED_DOCS = "_work-items"  # the folder `exclude_docs` of zensical.toml keeps out of the site
PHASES = ("prepare", "publish")
GUIDES_FOLDER = "guides"
STEP_KEYS = {"id", "phase", "title"}
FENCES = ("```", "~~~")


def headings(page, level):
    """Return the headings of one level in a Markdown page, leaving out lines inside fenced code blocks."""
    prefix = "#" * level + " "
    found = []
    in_fence = False
    for line in page.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith(FENCES):
            in_fence = not in_fence
        elif not in_fence and line.startswith(prefix):
            found.append(line[len(prefix):].strip())
    return found


def is_subsequence(required, found):
    """Whether every item of `required` occurs in `found`, in the same order."""
    remaining = iter(found)
    return all(item in remaining for item in required)


def check_steps():
    problems = []
    steps = yaml.safe_load(STEPS_FILE.read_text(encoding="utf-8"))["steps"]

    listed = set()
    for step in steps:
        keys = set(step)
        if keys != STEP_KEYS:
            problems.append(f"data/steps.yaml: a step has exactly the keys {sorted(STEP_KEYS)}, found {sorted(keys)}")
            continue
        if step["phase"] not in PHASES:
            problems.append(f"data/steps.yaml: {step['id']} has the phase `{step['phase']}`, which must be one of {list(PHASES)}")
            continue
        folder = Path(step["phase"]) / step["id"]
        listed.add(folder)
        index = DOCS_DIR / folder / "index.md"
        if not index.is_file():
            problems.append(f"docs/{folder}/index.md is missing for the step {step['id']} of data/steps.yaml")
        elif headings(index, 1) != [step["title"]]:
            problems.append(f"docs/{folder}/index.md must have the single heading `# {step['title']}`, the step's title in data/steps.yaml")

    on_disk = {folder.relative_to(DOCS_DIR) for phase in PHASES for folder in (DOCS_DIR / phase).iterdir() if folder.is_dir()}
    for folder in sorted(on_disk - listed):
        problems.append(f"docs/{folder}/ is not a step of data/steps.yaml")
    return problems


def check_guideline_pages():
    problems = []
    sections = headings(TEMPLATE, 2)
    for phase in PHASES:
        for page in sorted((DOCS_DIR / phase).glob("*/*.md")):
            if page.name == "index.md":
                continue
            name = page.relative_to(ROOT)
            if len(headings(page, 1)) != 1:
                problems.append(f"{name}: a guideline has exactly one top-level heading, the recommendation")
            if not is_subsequence(sections, headings(page, 2)):
                problems.append(f"{name}: a guideline has these sections, in this order: {', '.join(sections)}")
    return problems


def check_guide_pages():
    problems = []
    for phase in PHASES:
        for page in sorted((DOCS_DIR / phase).glob("*/*/**/*.md")):
            name = page.relative_to(ROOT)
            step_folder = DOCS_DIR / phase / page.relative_to(DOCS_DIR / phase).parts[0]
            if page.parent != step_folder / GUIDES_FOLDER:
                problems.append(f"{name}: a page below a step folder is a guide and belongs in its `{GUIDES_FOLDER}/` folder")
            elif len(headings(page, 1)) != 1:
                problems.append(f"{name}: a guide has exactly one top-level heading, its title")
    return problems


def check_tables():
    problems = []
    for table in TABLES:
        try:
            load_entries(table)
        except ValueError as error:
            problems.append(str(error))
    return problems


def nav_pages(entries):
    """Return the page paths of a `nav` list, in which an entry is a path, a titled path or a titled list of entries."""
    pages = []
    for entry in entries:
        targets = entry.values() if isinstance(entry, dict) else [entry]
        for target in targets:
            pages += nav_pages(target) if isinstance(target, list) else [target]
    return pages


def check_nav():
    problems = []
    config = tomllib.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    in_nav = set(nav_pages(config["project"]["nav"]))
    generated = {f"reference/{table.name}.md" for table in TABLES}
    on_disk = {
        page.relative_to(DOCS_DIR).as_posix()
        for page in DOCS_DIR.rglob("*.md")
        if EXCLUDED_DOCS not in page.relative_to(DOCS_DIR).parts
    }
    for page in sorted(on_disk - in_nav - generated):
        problems.append(f"docs/{page} is not in the `nav` of zensical.toml; add it to the list of its section")
    for page in sorted(in_nav - on_disk - generated):
        problems.append(f"zensical.toml: the `nav` entry `{page}` is not a page under docs/")
    return problems


def main():
    problems = check_steps() + check_guideline_pages() + check_guide_pages() + check_tables() + check_nav()
    for problem in problems:
        print(problem)
    if problems:
        sys.exit(1)
    print("All checks passed.")


if __name__ == "__main__":
    main()
