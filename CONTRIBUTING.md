# Contributing

A guideline is one recommendation on one page. There are two ways to contribute one.

## Propose a guideline in an issue

Open a [new issue](https://github.com/Neural-Systems-at-UIO/data-sharing-guidelines/issues/new/choose) and choose "Propose a guideline". The form asks for the sections of a guideline page. A maintainer writes the page from the answers.

## Write the page

1. Find the step the guideline belongs to: a folder under `docs/prepare/` or `docs/publish/`. `data/steps.yaml` lists the steps.
2. Add a Markdown file to that folder, named after the recommendation in lower case with hyphens, for example `name-files-by-subject.md`. On GitHub, "Add file" in the folder view does this without a checkout.
3. Copy [`templates/guideline.md`](templates/guideline.md) into the file and fill in every section. The heading is the recommendation as one imperative sentence.
4. Add the file to the list of its step in the `nav` of `zensical.toml`, in the order the step's pages should be read.
5. Open a pull request. The `Site` workflow runs `tools/check_guidelines.py` and builds the site.

What a data type adds to a step goes on the data type's page under `docs/domains/`, in a section named after the step.

## Write a step page

The `index.md` of a step folder is a guide for a person who carries out the step: numbered steps from the starting point to the result, with the commands or the choices of each, and a link to the guideline behind it. A step without guideline pages has a step page only.

A step with more than one guide, such as one for one or two notebooks and one for more, keeps each guide in its own page in the folder `guides/` of the step, and its `index.md` says which guide to follow when and links to each. Add the guides to the `nav` of `zensical.toml` after the step's `index.md`. `tools/check_guidelines.py` reads a page in `guides/` as a guide, not as a guideline.

Write each numbered step as a second-level heading that starts with its number and a full stop, such as `## 3. List the packages`. The site shows a run of such headings as steps: the number in a green circle, on a line down the left of the run. A second-level heading without a number, such as `## Before you start`, ends the run.

The guideline pages hold the reasons and the checks. Say a thing once: the step page says what to do, and links to the guideline that says why.

## Write plain Markdown

Use headings, paragraphs, lists, tables, links and fenced code blocks only. Programs read the Markdown files as they are, without building the site, so syntax that only the site generator understands reaches them as literal text. This rules out admonitions (`!!! note`), content tabs and include directives.

State a recommendation so that it can be checked. "Use clear file names" cannot be checked; "Start every file name with the subject identifier" can.

## Add a row to a table

The file formats and the metadata fields are YAML lists in `data/`. Each file starts with a comment that names the keys of an entry and gives an example. Add an entry with exactly those keys. The pages under `docs/reference/` are written from these files when the site is built.

## Add or rename a step

Add the step to `data/steps.yaml`, create `docs/<phase>/<id>/index.md` with the step's title as its heading, and add the step to the `nav` of `zensical.toml` and to the lists in `docs/index.md` and `.github/ISSUE_TEMPLATE/propose-guideline.yml`. In `docs/index.md` a step is a list item with its link on the first line and one indented line below it that says what the step covers; the landing page shows each item as a tile. The rules "Icons of the tiles" in `docs/stylesheets/ebrains.css` give a tile under Prepare its icon by the page it links to; a step without a rule gets the document icon.

## Check and build locally

```bash
pip install -r requirements.txt
```

```bash
python3 tools/check_guidelines.py
```

```bash
python3 tools/render_tables.py
```

```bash
zensical serve
```
