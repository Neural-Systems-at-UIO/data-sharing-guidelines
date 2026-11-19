# Archive the notebooks and give them a DOI

## Recommendation

Keep the notebooks in a public git repository. When the dataset or the publication is released, make a release of the repository and archive it in a repository that gives a DOI, such as Zenodo, which archives a GitHub release and gives it a DOI.

- Put a `CITATION.cff` in the repository with the title and the authors.
- Name the DOI of the dataset in the README of the notebooks.
- Give the DOI of the notebooks to the curator of the dataset, and cite it in the data descriptor.

## Why

Notebooks change after the dataset is published. A DOI names one version of them, so a reader gets the notebooks that made the published figures, not a later state of the repository.

A copy of the notebooks in the bucket of the dataset has no history and no version, and a change of it needs a new version of the dataset.

## Applies to

Notebooks that are shared with a published dataset. How the DOI of the notebooks is recorded in the metadata of the dataset is agreed with the curator.

## Example

A repository `cortex-cell-atlas-notebooks` on GitHub, with the release `v1.0.0` archived on Zenodo under its own DOI. The README starts with "Notebooks for the dataset *Cell positions in the mouse cortex*, https://doi.org/10.25493/XXXX-XXXX", and the data descriptor of the dataset cites the DOI of the release under its usage notes.

## Counter-example

The notebooks are uploaded to the bucket of the dataset as a folder `notebooks_final/`. Six months later two of them are replaced. Which version made the figures of the publication cannot be found out.

## How to check

The notebooks pass when:

1. their DOI resolves to an archive that holds the notebooks, the environment file and the lock file;
2. the README names the DOI of the dataset;
3. the data descriptor of the dataset cites the DOI of the notebooks.
