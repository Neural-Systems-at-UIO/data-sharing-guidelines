# curation-guidelines

Central guidelines for curating a dataset via EBRAINS Data & Knowledge Services: how a data provider prepares a dataset for sharing, and how a curator turns the submitted dataset into a published one.

The guidelines are written once, for three kinds of reader:

- people, who read the website built from `docs/` with [Zensical](https://zensical.org);
- agent skills, which take the pages of the step they carry out as reference material;
- the curation platform, which takes its guidance texts and lookup tables from the pages and from `data/`.

The pages are plain Markdown and the tables are YAML, so that a skill or the platform can read the same files the website is built from.

## Layout

| Path | Holds |
|---|---|
| `docs/prepare/` | Steps a data provider carries out up to and including the submission of the dataset, one folder per step |
| `docs/curate/` | Steps the curator and the data provider carry out after the dataset is submitted, one folder per step |
| `docs/domains/` | What a data type adds to the steps, one page per data type |
| `docs/models-and-software/` | How models and software are shared, one page each |
| `docs/about/` | What curation is, openMINDS, the services for published data, and frequently asked questions |
| `docs/reference/` | The glossary, and the pages written from the tables in `data/` |
| `data/steps.yaml` | The steps in the order they are carried out, their phase and the agent skills that carry them out |
| `data/file-formats.yaml`, `data/metadata-fields.yaml` | Tables that programs read; `tools/render_tables.py` writes their pages |
| `templates/guideline.md` | The sections every guideline page has |
| `tools/check_guidelines.py` | Checks the pages against the template, the step list and the `nav` of `zensical.toml` |

In a step folder, `index.md` says what the step covers and who reads it, and every other page is one guideline.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose or write a guideline and how to build the site locally.

## Licence

[Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0).
