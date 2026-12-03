# Set the session in one parameters cell

## Recommendation

A notebook that works on one session has one code cell that assigns the session, and that cell has the cell tag `parameters`:

```python
SESSION = "session-01"
```

No other cell names a session. The identifiers come from a session manifest in the repository, a table `sessions.csv` with one row per session and the columns `session_id`, `subject_id`, `relative_path` (the folder of the session below the data folder) and `description`.

## Why

Running the notebook for another session is then a change of one value. When the session is part of several file names in several cells, a reader has to find and change each of them, and a missed one mixes two sessions in one result.

[papermill](https://papermill.readthedocs.io) runs a notebook from the command line and sets the variables of the cell tagged `parameters`, so the same notebook file runs for any session without being edited.

## Applies to

Notebooks that work on one session, subject or sample at a time. Name the variable after that unit, such as `SUBJECT` or `SAMPLE`. A notebook that works on all sessions reads the manifest and has no parameters cell.

## Example

```python
# cell with the tag `parameters`
SESSION = "session-01"
```

```python
cells = load_session(SESSION)
```

Run for another session:

```bash
papermill notebooks/01_cell_positions.ipynb executed/01_cell_positions.ipynb -p SESSION session-02
```

## Counter-example

```python
cells = pd.read_csv("session1/cells.csv")
...
regions = pd.read_csv("session1/regions.csv")
...
plt.savefig("session1_overview.png")
```

The session is written in three cells. Changing the first two and not the third saves the figure of session 2 under the name of session 1.

## How to check

A notebook passes when exactly one code cell has the tag `parameters`, that cell assigns the session variable, and no other cell holds a session identifier. In a repository made with the notebook-sharing-template, `tools/check_notebooks.py` checks the first two.

Run the notebook with another session of the manifest. It passes when it runs to the end and its outputs carry the other session's identifier.
