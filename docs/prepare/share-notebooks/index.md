# Share notebooks

How to share Jupyter notebooks with a dataset, so that they run on a machine other than yours. There are two guides, chosen by the number of notebooks. Both start from Python notebooks that run on your own machine and end with a repository that has a lock file, a README and a DOI.

**Read by:** data providers who share notebooks, and curators who look at notebooks that come with a dataset.

## Choose a guide

- [Share one or two notebooks](guides/one-or-two-notebooks.md): without a template. You write `requirements.txt`, set the folders and the session in one cell of each notebook, and run each notebook once with papermill. Nothing tests the notebooks automatically.
- [Share three or more notebooks](guides/three-or-more-notebooks.md): with the [notebook-sharing-template](https://github.com/ehennestad/notebook-sharing-template). It adds the module `notebooks/dataset.py`, which finds and loads the data, a mini dataset, and a GitHub workflow that tests the notebooks on Linux, macOS and Windows on every push.

Each step of a guide links to the guideline behind it, which says why and how the result is checked. The guidelines are the same for both guides and are listed in the sidebar. [Keep file paths out of the notebooks](keep-file-paths-out-of-the-notebooks.md) names the exception that the guide for one or two notebooks relies on.

## Checking without the template

`nbshare` of [notebook-sharing-tools](https://github.com/ehennestad/notebook-sharing-tools) reads a folder of notebooks and a conda environment file as they are, and reports absolute paths, file names, cells that open a window without a tag, and packages that exist for one operating system only. The guidelines name its rules under "How to check".
