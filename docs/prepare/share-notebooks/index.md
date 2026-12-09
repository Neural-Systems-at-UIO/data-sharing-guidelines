# Share notebooks

A step-by-step guide to sharing Jupyter notebooks with a dataset, so that they run on a machine other than yours. It starts from notebooks that run on your own machine and ends with a repository that is tested on Linux, macOS and Windows and has a DOI.

The guide is for Python notebooks. Each step links to the guideline behind it, which says why and how the result is checked. The guidelines are also listed in the sidebar.

**Read by:** data providers who share notebooks, and curators who look at notebooks that come with a dataset.

## Before you start

You need:

- your notebooks, and the dataset or a part of it on your machine;
- Python 3.11 or later, and git;
- [uv](https://docs.astral.sh/uv/), which runs the template and writes the lock file;
- a GitHub account.

The steps use the [notebook-sharing-template](https://github.com/ehennestad/notebook-sharing-template), which creates the repository with the files the steps refer to. The template repository is private at present; ask the curation team for access.

## With one or two notebooks

Take this route when the repository will hold one or two notebooks. It does without the template, and so without the module `notebooks/dataset.py`, the configuration files, the mini dataset and the workflow of the steps below. Nothing tests the notebooks automatically on this route. When there are more notebooks, start at step 1.

1. Put the notebooks in a git repository, in one folder such as `notebooks/`, together with the modules they import.

2. Write `requirements.txt` by hand: the packages the notebooks import, and `jupyterlab`, `ipykernel` and `papermill`, each with a lower bound such as `pandas>=2.2`. Install it into a fresh environment with the commands of step 3. Remove every line of a cell that installs a package, such as `%pip install`. Guidelines: [List only the packages the notebooks import](list-only-the-packages-the-notebooks-import.md), [Install with pip unless a package needs conda](install-with-pip-unless-a-package-needs-conda.md).

3. In each notebook, set the folders in one code cell near the top, together with the session if the notebook works on one session at a time, and give that cell the tag `parameters` as in step 5:

    ```python
    SESSION = "session-01"
    DATA_ROOT = "data"         # the downloaded dataset; only read
    OUTPUT_ROOT = "outputs"    # the files the notebook writes
    ```

    Build every path in the other cells from these variables, such as `Path(DATA_ROOT) / SESSION / "cells.csv"`. No other cell names a folder, and the notebook writes nothing into the data folder. Guidelines: [Keep file paths out of the notebooks](keep-file-paths-out-of-the-notebooks.md), which names this exception, and [Set the session in one parameters cell](set-the-session-in-one-parameters-cell.md).

4. Add the type of each notebook to the Notebook metadata as in step 5. Use `batch` for a notebook that runs from the first cell to the last without you, `interactive` for one that needs you at the screen throughout, and `record` for one that shows how the data was made and reads files that are not shared, so that no reader can run it. If a notebook opens a desktop window, do step 6 as well. Guideline: [Tag the cells that need a desktop display](tag-the-cells-that-need-a-desktop-display.md).

5. Write the lock file with the command of step 10. Guideline: [Record the exact versions in a lock file](record-the-exact-versions-in-a-lock-file.md).

6. Create a folder `executed/`, and run each batch notebook once on the dataset, in the fresh environment:

    ```bash
    papermill notebooks/01_cell_positions.ipynb executed/01_cell_positions.ipynb -p DATA_ROOT /path/to/the/dataset
    ```

    papermill writes an executed copy to `executed/` and leaves the notebook file as it is, with `data` as its folder. This run is level 3 of [State how the notebooks were tested](state-how-the-notebooks-were-tested.md), which also says what the run log holds. Run an interactive notebook by hand to its last cell.

7. Write `README.md` with the seven points of [Describe the notebooks in a README](describe-the-notebooks-in-a-readme.md). For each notebook, give its type, the files it reads and the files it writes. For a record notebook, say which of the files it reads are not shared.

8. Check the notebooks with `nbshare check <folder>`; see [Checking without the template](#checking-without-the-template). Correct every finding that is an error. `nbshare` reports each file name in a notebook as `NB105`, a warning: on this route, a file name that is joined to `DATA_ROOT` or `OUTPUT_ROOT` is as intended.

9. Publish the repository and get a DOI as in step 14. Guideline: [Archive the notebooks and give them a DOI](archive-the-notebooks-and-give-them-a-doi.md).

## 1. Create the repository

```bash
uvx copier copy gh:ehennestad/notebook-sharing-template my-dataset-notebooks
```

Answer the questions. Choose `pip` for the environment unless you already know that a package you need is on conda only; step 3 tells you how to find out. Say yes to the napari example if your notebooks open a napari viewer.

```bash
cd my-dataset-notebooks
git init
```

The new folder holds an example notebook, an example mini dataset and the tools of the later steps. It runs as it is, so you can try steps 8 and 9 before changing anything.

## 2. Move your notebooks in

Copy your notebooks into `notebooks/`, and delete the example notebooks once you have seen how they are built. Give the notebooks names that sort in the order they are run in, such as `01_preprocessing.ipynb` and `02_figure_3.ipynb`.

Clear the outputs before you commit (in JupyterLab: Edit, Clear Outputs of All Cells), so that the repository stays small.

## 3. List the packages

Open `requirements.txt` and replace the example packages with the packages your notebooks import, one per line with a lower bound, such as `scanpy>=1.11`. Keep `pyyaml`, which `notebooks/dataset.py` imports, and the four packages under "What opens and runs the notebooks".

Do not paste the output of `pip freeze` or `conda env export`. Those list every package on your machine, among them packages that do not exist on other operating systems.

Then install into a fresh environment:

```bash
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

If a package cannot be installed with pip, or the notebooks need a program that pip does not install, such as R, create the repository again with the answer `pixi` and list the packages in `pixi.toml`.

Guidelines: [List only the packages the notebooks import](list-only-the-packages-the-notebooks-import.md), [Install with pip unless a package needs conda](install-with-pip-unless-a-package-needs-conda.md).

## 4. Take the file paths out

This is the step that takes the most work. When it is done, no notebook holds a path or a file name.

1. List your sessions in `sessions.csv`: one row per session with its identifier and its folder below the data folder.
2. Open `notebooks/dataset.py` and rewrite `load_session` so that it reads the files of one session and returns what your notebooks work on. This function is the only place that names the files.
3. In the notebooks, replace every line that reads a file with a call of `load_session(SESSION)`, and every `savefig` with `save_figure(figure, "name")`.
4. Tell the notebooks where your copy of the dataset is. Create a file `config.local.yaml` next to `config.yaml` with one line:

    ```yaml
    data_root: /path/to/the/dataset
    ```

    Git ignores this file, so your path stays on your machine.

Guideline: [Keep file paths out of the notebooks](keep-file-paths-out-of-the-notebooks.md).

## 5. Set the session in one cell

In each notebook, keep one cell near the top that holds only

```python
SESSION = "session-01"
```

and give that cell the tag `parameters`. In JupyterLab, select the cell, open the Property Inspector (the gear icon in the right sidebar), and add the tag under Common Tools. Remove the session identifier from every other cell.

In the same panel, under Advanced Tools, add the type of the notebook to the Notebook metadata:

```json
"notebook_sharing": {"type": "batch"}
```

Use `batch` for a notebook that runs from the first cell to the last without you, `interactive` for one that needs you at the screen throughout, and `record` for one that shows how the data was made and reads files that are not shared, so that no reader can run it. A record notebook needs no `parameters` cell. The check of step 8 does not import what a record notebook imports, but it imports what every `.py` file in `notebooks/` imports: keep code that only a record notebook uses in that notebook.

Guideline: [Set the session in one parameters cell](set-the-session-in-one-parameters-cell.md).

## 6. Deal with cells that open a window

Skip this step if no notebook opens napari or another desktop window.

1. Give every cell that opens or uses the window the tag `skip-execution`.
2. If you make something by hand in the window, such as drawing a region, save it in a tagged cell with `save_manual_result("name", value)`, and read it in the next, untagged cell with `load_manual_result("name")`.
3. Draw the figure from the loaded value with matplotlib.
4. Commit the files that appear in `manual_results/`.

The notebook then gives the same figure whether or not the window was opened.

Guidelines: [Tag the cells that need a desktop display](tag-the-cells-that-need-a-desktop-display.md), [Save what is made by hand to a file](save-what-is-made-by-hand-to-a-file.md).

## 7. Add a mini dataset

Replace the example in `mini_data/` with a small part of one of your sessions, cut down until git can hold it, in the folder that `sessions.csv` gives for that session. Set `default_session` in `config.yaml` to that session.

Guideline: [Provide a mini dataset that the notebooks run on](provide-a-mini-dataset.md).

## 8. Check the notebooks

```bash
python tools/check_notebooks.py
```

This checks the tags and types of steps 5 and 6 and imports every package the notebooks use, except those of record notebooks. It needs no data. Fix what it reports until the last line is `Level 1 passed.`

A cell that the check cannot read as Python, such as a `%%bash` cell, is listed under its notebook as `cell 4 was not parsed; its imports are not checked`. Add the packages that such a cell needs to `requirements.txt` yourself.

## 9. Run the notebooks on the mini dataset

```bash
python tools/run_notebooks.py --data-root mini_data
```

Every batch notebook is run from the first cell to the last, without the cells tagged `skip-execution`. The executed copies are written to `executed/` and the figures to `outputs/`. A notebook that fails is listed with the cell and the error.

## 10. Write the lock file

```bash
uv pip compile requirements.txt --universal --python-version 3.12 -o requirements-lock.txt
```

Use the Python version you answered in step 1. The file records the exact version of every package for Linux, macOS and Windows. Then install from it into the environment of step 3, so that the environment has the versions the file lists:

```bash
python -m pip install -r requirements-lock.txt
```

Whenever you change `requirements.txt`, write the lock file again and install from it again.

Guideline: [Record the exact versions in a lock file](record-the-exact-versions-in-a-lock-file.md).

## 11. Fill in the README

Open `README.md` and replace every line that starts with `TODO`: what the notebooks show, what each notebook makes, and where the dataset is downloaded.

Guideline: [Describe the notebooks in a README](describe-the-notebooks-in-a-readme.md).

## 12. Push to GitHub and read the test results

Commit everything, create a repository on GitHub and push to it. The workflow `Notebooks` then runs by itself:

- level 1: steps 3 and 8 on Linux, macOS and Windows;
- level 2: step 9 on Linux.

Open the Actions tab of the repository. A warning that names `requirements-lock.txt` means that the lock file is not in the repository and the workflow installed from `requirements.txt`; commit the file of step 10 and push again. When both are green, enter the operating systems and the date in the table under "Tested" in the README.

Guideline: [State how the notebooks were tested](state-how-the-notebooks-were-tested.md).

## 13. Run once on the full dataset

Before you publish, install from the lock file as in step 10, so that the checksum of `requirements-lock.txt` in the run log names the versions that ran. Then run every batch notebook once on the full dataset:

```bash
python tools/run_notebooks.py --level 3 --log
```

Commit `run_log.csv`, which now has one row per notebook, and add the run to the table under "Tested".

## 14. Publish and get a DOI

1. Make the GitHub repository public.
2. Sign in to [Zenodo](https://zenodo.org) with GitHub, and switch the repository on in the GitHub section of your Zenodo account.
3. Create a release of the repository on GitHub, and attach the notebooks in `executed/` to it. Zenodo archives the release and shows its DOI.
4. Write the DOI of the dataset into the README, and send the DOI of the notebooks to your curator.

Guideline: [Archive the notebooks and give them a DOI](archive-the-notebooks-and-give-them-a-doi.md).

## Checking without the template

`nbshare` of [notebook-sharing-tools](https://github.com/ehennestad/notebook-sharing-tools) reads a folder of notebooks and a conda environment file as they are, and reports absolute paths, file names, cells that open a window without a tag, and packages that exist for one operating system only. The guidelines name its rules under "How to check".
