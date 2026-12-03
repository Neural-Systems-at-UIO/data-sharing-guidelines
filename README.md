# data-sharing-guidelines

Guidelines for data providers who share a dataset through EBRAINS Data & Knowledge Services: how to prepare the dataset, and how to take it through the steps to publication.

The guidelines are written once, for two kinds of reader:

- people, who read the [website](https://neural-systems-at-uio.github.io/data-sharing-guidelines/) built from `docs/` with [Zensical](https://zensical.org);
- programs, which read the pages and the tables in `data/` as they are.

The pages are plain Markdown and the tables are YAML, so that a program can read the same files the website is built from.

## Layout

| Path | Holds |
|---|---|
| `docs/prepare/` | What a data provider does with the dataset itself before sharing it, one folder per step |
| `docs/publish/` | The steps of the EBRAINS process, from the curation request to the release, one folder per step |
| `docs/domains/` | What a data type adds to the steps, one page per data type |
| `docs/models-and-software/` | How models and software are shared, one page each |
| `docs/about/` | What curation is, openMINDS, the services for published data, and frequently asked questions |
| `docs/reference/` | The glossary, and the pages written from the tables in `data/` |
| `docs/stylesheets/ebrains.css` | The look of the [EBRAINS Design System](https://design.ebrains.eu) on every page, with steps, code blocks, bullets and links to other sites like those of the [EBRAINS Handbook](https://handbook.ebrains.eu), and the layout of the landing page: the hero, and the lists under Prepare, Publish, and Models and software as tiles like the handbook's |
| `docs/assets/` | The EBRAINS logo, the favicon, and the fonts and icons the stylesheet loads |
| `docs/javascripts/ebrains.js` | The markup the stylesheet needs for two things: it wraps the numbered `h2` headings of a guide as steps, and it copies the language of a code block to the block's top bar |
| `overrides/home.html` | The template of the landing page, `docs/index.md` |
| `data/steps.yaml` | The steps in the order they are carried out, and their phase |
| `data/file-formats.yaml`, `data/metadata-fields.yaml` | Tables that programs read; `tools/render_tables.py` writes their pages |
| `templates/guideline.md` | The sections every guideline page has |
| `tools/check_guidelines.py` | Checks the pages against the template, the step list and the `nav` of `zensical.toml` |

In a step folder, `index.md` is the step page: a guide that takes the reader through the step. Every other page in the folder is one guideline: a single recommendation with its reason, an example and how it is checked.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose or write a guideline and how to build the site locally.

## Licence

[Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0).

The files in `docs/assets/` are not covered by that licence:

- `ebrains-logo.svg` is an unchanged copy of the negative variant of the EBRAINS logo from `@ebrains/svgs` 0.9.0, which licenses its logos under [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/). `favicon.svg` is an unchanged copy from `@ebrains/assets` 0.9.1.
- The fonts in `fonts/` are unchanged copies of Inter and IBM Plex, as shipped in `@ebrains/assets` 0.9.1. Both are licensed under the SIL Open Font License 1.1; the licence texts are in the same folder.
- The icons in `icons/` are [Carbon](https://carbondesignsystem.com) icons, with the shapes that `@ebrains/components` 3.2.0 ships, written as SVG files. Carbon is licensed under the Apache License 2.0; the licence text is in the same folder. The arrow that `docs/stylesheets/ebrains.css` draws after a link to another site is Carbon's `arrow--up-right` icon, under the same licence.
