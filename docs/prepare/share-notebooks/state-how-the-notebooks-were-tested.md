# State how the notebooks were tested

## Recommendation

Say in the README which of these levels the notebooks reached, on which operating systems, and on which date:

| Level | What was tested | Data |
|---|---|---|
| 1 | The environment installs, and every package the notebooks import can be imported, on Linux, macOS and Windows. | None |
| 2 | Every batch notebook runs from the first cell to the last on the mini dataset. | The mini dataset |
| 3 | Every batch notebook ran once from the first cell to the last on the full dataset, for one session. | The full dataset |

For level 3, keep a run log in the repository with one row per notebook: date, session, status, duration, operating system, Python version and the checksum of the lock file. Keep the executed copies of the notebooks with the release.

## Why

A reader cannot tell from a notebook whether it ever ran outside the author's machine. With the level, the platforms and the date, a reader knows what to expect, and whether a failure is new.

Levels 1 and 2 need no large data and can run automatically on every change. Level 3 takes the full dataset and is done once per release.

## Applies to

Every repository of shared notebooks. A repository without a mini dataset states level 1 and, when it was done, level 3.

## Example

```markdown
## Tested

| Level | What was tested | Platforms | Date |
|---|---|---|---|
| 1 | Environment and imports | Ubuntu 24.04, macOS 15 (Apple silicon), Windows Server 2025 | 2026-11-19 |
| 2 | Batch notebooks on `mini_data/` | Ubuntu 24.04 | 2026-11-19 |
| 3 | Batch notebooks on the full dataset, session `session-01` | macOS 15 (Apple silicon) | 2026-11-12 |
```

## Counter-example

"The notebooks were run with Python 3.12." The sentence does not say on which system, on which data, or whether they ran to the end.

## How to check

The README passes when it names a level, the operating systems and a date. For levels 1 and 2, the repository has a workflow that ran them, and its last run passed. For level 3, the run log has a row with the status `passed` for every batch notebook, and the checksum in the rows is that of the lock file in the repository.
