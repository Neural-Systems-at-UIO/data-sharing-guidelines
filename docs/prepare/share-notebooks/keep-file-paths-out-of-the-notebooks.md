# Keep file paths out of the notebooks

## Recommendation

Write no path and no file name in a notebook. A notebook gets its data by calling a function of a module that lies next to the notebooks, and saves its figures through a function of that module.

The module takes the folder of the dataset from a setting outside the notebooks, in this order:

1. an environment variable, such as `NOTEBOOK_DATA_ROOT`;
2. a configuration file of the reader's machine that git ignores, such as `config.local.yaml`;
3. a configuration file of the repository, such as `config.yaml`, with a default folder.

The module is the only place that names the files of a session.

## Why

An absolute path such as `/home/anna/project/session1/cells.csv` exists on the author's machine only. A file name without a folder, such as `cells.csv`, is looked for in the folder the notebook is started from, so the notebook runs only when it lies beside the data.

A reader who keeps the dataset elsewhere then edits every cell that names a file, in every notebook. With the folder in one setting, the reader changes one value and no notebook.

## Applies to

Every notebook that reads files of the dataset or writes files. A URL of a public resource is not a path of the author's machine and may stay in a notebook.

## Example

`notebooks/dataset.py`:

```python
def load_session(session):
    return pd.read_csv(session_path(session) / "cells.csv")
```

A notebook:

```python
from dataset import load_session, save_figure

cells = load_session(SESSION)
...
save_figure(figure, f"cell_positions_{SESSION}")
```

## Counter-example

```python
cells = pd.read_csv("/home/anna/project/session1/cells.csv")
adata = sc.read_h5ad("session1_annotated.h5ad")
plt.savefig("Figure3B.png")
```

The first line runs on one machine. The other two run only when the notebook is started in the folder that holds `session1_annotated.h5ad`, and write the figure into that folder.

## How to check

Read the string literals of the code cells. The notebooks pass when no string is an absolute path, a path that starts with `~/` or `../`, or a file name with the extension of a data file or figure.

`nbshare check-paths <folder>` reports these as `NB101` to `NB105`.
