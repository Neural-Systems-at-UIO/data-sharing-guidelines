# Share one or two notebooks

A step-by-step guide to sharing one or two Jupyter notebooks with a dataset, so that they run on a machine other than yours. It does without the notebook-sharing-template, and so without the module `notebooks/dataset.py`, the configuration files, the mini dataset and the workflow that the template adds. Nothing tests the notebooks automatically. For three or more notebooks, follow [Share three or more notebooks](three-or-more-notebooks.md).

The guide is for Python notebooks. Each step links to the guideline behind it, which says why and how the result is checked. The guidelines are also listed in the sidebar.

**Read by:** data providers who share notebooks, and curators who look at notebooks that come with a dataset.

## Before you start

You need:

- your notebooks, and the dataset on your machine;
- Python 3.11 or later, and git;
- [uv](https://docs.astral.sh/uv/), which writes the lock file;
- a GitHub account.

## 1. Put the notebooks in a repository

Put the notebooks in a git repository, in one folder such as `notebooks/`, together with the modules they import.

## 2. List the packages

Write `requirements.txt` by hand: the packages the notebooks import, and `jupyterlab`, `ipykernel` and `papermill`, each with a lower bound such as `pandas>=2.2`. Leave out the packages that only a record notebook imports (step 4). Remove every line of a cell that installs a package, such as `%pip install`.

Then install into a fresh environment:

```bash
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

Guidelines: [List only the packages the notebooks import](../list-only-the-packages-the-notebooks-import.md), [Install with pip unless a package needs conda](../install-with-pip-unless-a-package-needs-conda.md).

## 3. Set the folders and the session in one cell

In each notebook, set the folders in one code cell near the top, together with the session if the notebook works on one session at a time:

```python
SESSION = "session-01"
DATA_ROOT = "data"         # the downloaded dataset; only read
OUTPUT_ROOT = "outputs"    # the files the notebook writes
```

Give that cell the tag `parameters`. In JupyterLab, select the cell, open the Property Inspector (the gear icon in the right sidebar), and add the tag under Common Tools.

Build every path in the other cells from these variables, such as `Path(DATA_ROOT) / SESSION / "cells.csv"`. No other cell names a folder, and the notebook writes nothing into the data folder.

Guidelines: [Keep file paths out of the notebooks](../keep-file-paths-out-of-the-notebooks.md), which names this exception, and [Set the session in one parameters cell](../set-the-session-in-one-parameters-cell.md).

## 4. Give each notebook a type

In the Property Inspector, under Advanced Tools, add the type of the notebook to the Notebook metadata:

```json
"notebook_sharing": {"type": "batch"}
```

Use `batch` for a notebook that runs from the first cell to the last without you, `interactive` for one that needs you at the screen throughout, and `record` for one that shows how the data was made and reads files that are not shared, so that no reader can run it.

If a notebook opens a napari viewer or another desktop window, give every cell that opens or uses the window the tag `skip-execution`. Save what you make by hand in the window, such as a drawn region, to a file, and read that file in the next, untagged cell.

Guidelines: [Tag the cells that need a desktop display](../tag-the-cells-that-need-a-desktop-display.md), [Save what is made by hand to a file](../save-what-is-made-by-hand-to-a-file.md).

## 5. Write the lock file

```bash
uv pip compile requirements.txt --universal --python-version 3.12 -o requirements-lock.txt
```

Give the Python version of the environment of step 2. The file records the exact version of every package for Linux, macOS and Windows. Then install from it, so that the environment has the versions the file lists:

```bash
python -m pip install -r requirements-lock.txt
```

Whenever you change `requirements.txt`, write the lock file again and install from it again.

Guideline: [Record the exact versions in a lock file](../record-the-exact-versions-in-a-lock-file.md).

## 6. Run each notebook once on the dataset

Create a folder `executed/`, and run each batch notebook once on the dataset, in the environment of step 5:

```bash
papermill notebooks/01_cell_positions.ipynb executed/01_cell_positions.ipynb -p DATA_ROOT /path/to/the/dataset
```

papermill writes an executed copy to `executed/` and leaves the notebook file as it is, with `data` as its folder. Run an interactive notebook by hand to its last cell.

This run is level 3 of [State how the notebooks were tested](../state-how-the-notebooks-were-tested.md), which also says what the run log holds.

## 7. Write the README

Write `README.md` with the seven points of [Describe the notebooks in a README](../describe-the-notebooks-in-a-readme.md). For each notebook, give its type, the files it reads and the files it writes. For a record notebook, say which of the files it reads are not shared.

## 8. Check the notebooks

Run `nbshare check <folder>` on the folder of the notebooks. `nbshare` is described under [Checking without the template](../index.md#checking-without-the-template). Correct every finding that is an error. `nbshare` reports each file name in a notebook as `NB105`, a warning: in this guide, a file name that is joined to `DATA_ROOT` or `OUTPUT_ROOT` is as intended.

## 9. Publish and get a DOI

1. Push the repository to GitHub and make it public.
2. Sign in to [Zenodo](https://zenodo.org) with GitHub, and switch the repository on in the GitHub section of your Zenodo account.
3. Create a release of the repository on GitHub, and attach the notebooks in `executed/` to it. Zenodo archives the release and shows its DOI.
4. Write the DOI of the dataset into the README, and send the DOI of the notebooks to your curator.

Guideline: [Archive the notebooks and give them a DOI](../archive-the-notebooks-and-give-them-a-doi.md).
