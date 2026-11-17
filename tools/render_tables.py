#!/usr/bin/env python3
"""Write the reference pages of the site from the tables in data/.

    python3 tools/render_tables.py

Each table is a YAML file in data/ holding one list of entries. Its page goes to docs/reference/, where the
site build reads it. The pages are build output and are not committed.

Requires PyYAML, and Python 3.11 for tomllib.
"""
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
PAGE_DIR = ROOT / "docs" / "reference"
EDIT_BRANCH = "main"


def as_text(value):
    return ", ".join(str(item) for item in value) if isinstance(value, list) else str(value)


def as_extensions(value):
    return ", ".join(f"`.{extension}`" for extension in value)


def as_code(value):
    return f"`{value}`"


@dataclass(frozen=True)
class Column:
    key: str  # of the entry in the YAML file
    heading: str  # of the column on the page
    render: Callable = as_text


@dataclass(frozen=True)
class Table:
    name: str  # of the YAML file in data/ and of the page in docs/reference/, without suffix
    list_key: str  # top-level key of the YAML file that holds the entries
    title: str
    intro: str
    columns: tuple[Column, ...]


TABLES = (
    Table(
        name="file-formats",
        list_key="formats",
        title="File formats",
        intro="File formats found in datasets, with the software that writes each one or the specification that defines it.",
        columns=(
            Column("extensions", "Extensions", as_extensions),
            Column("name", "Format"),
            Column("specification", "Software or specification"),
        ),
    ),
    Table(
        name="metadata-fields",
        list_key="fields",
        title="Metadata fields",
        intro="The metadata fields a dataset should carry: where a data provider records each one, and the openMINDS property it fills.",
        columns=(
            Column("name", "Field"),
            Column("description", "Description"),
            Column("stored_in", "Stored in"),
            Column("openminds", "openMINDS property", as_code),
        ),
    ),
)


def load_entries(table):
    """Return the entries of a table. Raises ValueError when an entry does not have exactly the table's columns."""
    source = DATA_DIR / f"{table.name}.yaml"
    document = yaml.safe_load(source.read_text(encoding="utf-8"))
    entries = document.get(table.list_key) if isinstance(document, dict) else None
    if not isinstance(entries, list):
        raise ValueError(f"data/{source.name}: the top-level key `{table.list_key}` must hold a list")

    expected = {column.key for column in table.columns}
    for number, entry in enumerate(entries, start=1):
        found = set(entry) if isinstance(entry, dict) else set()
        if found != expected:
            missing = ", ".join(sorted(expected - found)) or "none"
            unknown = ", ".join(sorted(found - expected)) or "none"
            raise ValueError(f"data/{source.name}: entry {number} must have the keys {sorted(expected)} (missing: {missing}; unknown: {unknown})")
    return entries


def as_cell(text):
    """Make text safe for one cell of a Markdown table, which ends at a pipe or a line break."""
    return " ".join(text.split()).replace("|", "\\|")


def render_page(table, entries, repo_url):
    lines = [f"# {table.title}", "", table.intro, ""]
    if entries:
        lines.append("| " + " | ".join(column.heading for column in table.columns) + " |")
        lines.append("|" + "|".join(" --- " for _ in table.columns) + "|")
        for entry in entries:
            lines.append("| " + " | ".join(as_cell(column.render(entry[column.key])) for column in table.columns) + " |")
    else:
        lines.append("No entries yet.")
    source = f"data/{table.name}.yaml"
    lines += ["", f"This page is generated from [`{source}`]({repo_url}/edit/{EDIT_BRANCH}/{source}). Edit that file to change it."]
    return "\n".join(lines) + "\n"


def main():
    config = tomllib.loads((ROOT / "zensical.toml").read_text(encoding="utf-8"))
    repo_url = config["project"]["repo_url"].rstrip("/")

    PAGE_DIR.mkdir(parents=True, exist_ok=True)
    for table in TABLES:
        try:
            entries = load_entries(table)
        except ValueError as error:
            sys.exit(str(error))
        page = PAGE_DIR / f"{table.name}.md"
        page.write_text(render_page(table, entries, repo_url), encoding="utf-8")
        print(f"{page.relative_to(ROOT)}: {len(entries)} entries")


if __name__ == "__main__":
    main()
