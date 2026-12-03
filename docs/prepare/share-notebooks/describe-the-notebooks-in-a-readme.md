# Describe the notebooks in a README

## Recommendation

Put a `README.md` at the top of the repository of the notebooks that says:

1. which dataset the notebooks belong to, with its DOI;
2. for each notebook: what it makes, such as "Figure 3B: cell density per region", and whether it is a batch, an interactive or a record notebook; for a record notebook, which of the files it reads are not shared;
3. where to download the data, how large it is, and how to tell the notebooks where it is;
4. how to install the environment, as the commands to type;
5. how to run a notebook, and how to choose the session;
6. how the notebooks were tested;
7. the licence, and how to cite the notebooks.

## Why

A folder of notebooks does not say in which order to run them, which figure each makes, or what has to be installed and downloaded first. A reader then has to open every notebook and read its code to find out.

## Applies to

Every repository of shared notebooks.

## Example

```markdown
## Notebooks

| Notebook | Type | What it makes |
|---|---|---|
| `notebooks/00_segment_cells.ipynb` | record | `cells.csv` of each session, from microscope images that are not part of the dataset |
| `notebooks/01_cell_positions.ipynb` | batch | Figure 1B: cell positions of one session, coloured by cell type |
| `notebooks/02_cells_in_region.ipynb` | batch, with napari cells | Figure 2A: cells inside a region drawn by hand |

## Get the data

Download the dataset (12 GB) from https://doi.org/10.25493/XXXX-XXXX and set the
environment variable `NOTEBOOK_DATA_ROOT` to its folder.
```

## Counter-example

```
notebooks_final/
  fig1.ipynb
  fig2_new.ipynb
  supplement.ipynb
  env/
    environment.yml
```

The names hint at which figure a notebook makes. Nothing says which data it needs, where the data must lie, or how the environment file is used.

## How to check

The README passes when it answers each of the seven points, and a reader who follows only the README gets one notebook to run on the mini dataset, or on the dataset when the repository has no mini dataset.
