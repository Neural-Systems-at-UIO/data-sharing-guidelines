# Provide a mini dataset that the notebooks run on

## Recommendation

Put a small part of the dataset in the repository of the notebooks, in a folder such as `mini_data/`: one session, cut down to a small region or a short time, small enough for git to hold.

Give it the folder layout of the dataset, so that the notebooks run on it unchanged when the data folder is set to `mini_data/`.

## Why

A dataset of several gigabytes cannot be downloaded each time the notebooks are tested, and a reader cannot try a notebook before downloading all of it. With a mini dataset the notebooks are run after every change, and a reader sees a notebook work within minutes of cloning the repository.

## Applies to

Datasets too large to keep in a git repository. A dataset that is small enough is its own mini dataset.

## Example

```
mini_data/
  session-01/
    cells.csv
sessions.csv
```

`sessions.csv` gives `session-01` as the folder of the session `session-01`, for the mini dataset and the dataset alike.

```bash
NOTEBOOK_DATA_ROOT=mini_data jupyter lab
```

## Counter-example

A folder `example/` with a file `test.csv` in a layout of its own, read by a separate notebook `demo.ipynb`. The demo runs, and says nothing about whether the notebooks of the publication run.

## How to check

Set the data folder to the mini dataset and run every batch notebook from the first cell to the last. The repository passes when all of them run to the end (level 2 of [State how the notebooks were tested](state-how-the-notebooks-were-tested.md)).
