# Organise data

A step-by-step guide to arranging the folders and naming the files of a dataset, so that a person or a program can tell which file belongs to which subject, session and recording. It starts from the folders as a lab keeps them and ends with a layout that passes the checks of the guidelines.

Each step links to the guideline behind it, which says why and how the result is checked. The guidelines are also listed in the sidebar. They are recommendations, not conditions for accepting a dataset.

**Read by:** data providers, and agents that propose and carry out a reorganisation.

## Before you start

**Check whether a standard covers your data.** Where [BIDS](https://bids-specification.readthedocs.io/en/stable/) covers the data type of your dataset, organise the dataset as BIDS prescribes, and skip this guide. The steps below apply the conventions of BIDS to the data types it does not cover. [Convert data](../convert-data/index.md) is the step for deciding on a standard.

**Work on a copy.** Reorganise a copy of the data, and keep the original until the copy has passed the check of step 9.

The steps follow one example through. A lab recorded electrophysiology and took images from two mice, and keeps the data like this:

```
data/
  final/
    Mouse 12/
      12.03.24/
        recording1.abf
        rec_2 (final).abf
        Slice2 image.tif
        events rec 2.xlsx
        spikes_rec2.csv
      19.03.24/
        recording1.abf
    Mouse 13/
      14.03.24/
        recording1.abf
        Slice1 image.tif
    detect_spikes.py
```

## 1. List every file

Write the path of every file into a text file. On macOS and Linux, in the top folder of the dataset:

```bash
find . -type f > files.txt
```

On Windows, in the Command Prompt:

```
dir /s /b /a-d > files.txt
```

Open the list in a spreadsheet, one file per row, and add these columns. They are filled in during the next steps:

| Column | What goes in it |
|---|---|
| subject | The animal, person or sample the file comes from |
| session | The day or visit it was recorded on |
| data type | The kind of measurement, such as electrophysiology or image |
| stage | Raw, derived, source or code |
| new path | Where the file goes, filled in at step 6 |

The table is the plan of the reorganisation. Fill it in completely before you move any file.

## 2. Set raw data, derived data and code apart

Fill in the stage of every file:

- **raw**: data as acquired, changed at most in name and file format;
- **derived**: files computed from the raw data, such as filtered signals and analysis results;
- **source**: files as the acquisition system wrote them, when you also share a converted version;
- **code**: scripts.

Raw data stays at the top of the dataset. Derived data goes in a folder `derivatives/`, source data in `sourcedata/` and scripts in `code/`.

In the example, `spikes_rec2.csv` was computed by `detect_spikes.py` from a recording, so it is derived. The script is code. Everything else is raw.

Guideline: [Keep raw, derived and source data apart](keep-raw-and-derived-data-apart.md).

## 3. Choose the folder levels

Decide what the folders stand for, from the outside in: subject, then session, then data type. Every branch of the dataset gets the same levels in the same order.

- Drop a level that distinguishes nothing. In the example, `data/` and `final/` each hold one folder, so both go.
- Keep the session level for all subjects when at least one subject has more than one session. Mouse 12 has two, so every mouse gets session folders.
- Add data type folders inside the session when the dataset holds more than one data type. The example has recordings and images, so each session gets `ephys/` and `image/` as needed.
- Leave out a level whose folders would each hold a single file.

The example gets the levels `subject / session / data type`.

Guidelines: [Give each folder level one meaning](give-each-folder-level-one-meaning.md), [Separate data types into folders](separate-data-types-into-folders.md).

## 4. Choose the keys and the identifiers

Each folder at a level is named as a key and a value joined by a hyphen, such as `sub-m012`.

1. **Pick a key for each level and for each thing a file is identified by.** Use the key BIDS defines where it has one: `sub` for subject, `ses` for session, `run`, `sample`. Otherwise pick one short lower-case English term, such as `rec` for recording or `slice`.
2. **Write each identifier with letters and digits only.** No spaces, no accented letters, no punctuation, and no hyphen or underscore inside an identifier. `Mouse 12` becomes `m012`.
3. **Do not let two identifiers differ only in upper and lower case**, such as `M12` and `m12`.
4. **Pick one term for each data type folder and for each kind of file.** Use the BIDS term where there is one, such as `anat`, `func`, `eeg` or `micr`; otherwise a short lower-case English term, such as `ephys` and `image`.

Write the choices down as a short list. For the example:

| Thing | Key or term | Example |
|---|---|---|
| Subject | `sub` | `sub-m012` |
| Session | `ses` | `ses-20240312` |
| Recording | `rec` | `rec-02` |
| Slice | `slice` | `slice-02` |
| Data type folders | | `ephys`, `image` |
| Kinds of file | | `ephys`, `image`, `events`, `spikes` |

Guidelines: [Name files as a chain of key-value pairs](name-files-as-key-value-pairs.md), [Use only letters, digits, hyphens and underscores in names](use-only-letters-digits-hyphens-and-underscores.md).

## 5. Number what comes in a sequence

Recordings, runs and slices are numbered by their position in the sequence. Write the number with leading zeros, with as many digits as the longest sequence in the dataset needs: `rec-01` to `rec-12`, not `rec-1` to `rec-12`.

An identifier that is a name, such as the animal number the lab already uses, stays as the lab writes it.

Guideline: [Number sequential data with padded indices](number-sequential-data-with-padded-indices.md).

## 6. Write the new path of every file

Fill in the last column of the table. A file name is the key-value pairs that identify the file, outermost first, then one word for what the file contains, then the extension:

```
<key>-<value>_<key>-<value>_<suffix>.<extension>
```

A file repeats the pair of every subject and session folder it lies in, so that its name identifies it without its folder.

| Old path | New path |
|---|---|
| `data/final/Mouse 12/12.03.24/recording1.abf` | `sub-m012/ses-20240312/ephys/sub-m012_ses-20240312_rec-01_ephys.abf` |
| `data/final/Mouse 12/12.03.24/rec_2 (final).abf` | `sub-m012/ses-20240312/ephys/sub-m012_ses-20240312_rec-02_ephys.abf` |
| `data/final/Mouse 12/12.03.24/Slice2 image.tif` | `sub-m012/ses-20240312/image/sub-m012_ses-20240312_slice-02_image.tif` |
| `data/final/Mouse 12/12.03.24/events rec 2.xlsx` | `sub-m012/ses-20240312/ephys/sub-m012_ses-20240312_rec-02_events.tsv` |
| `data/final/Mouse 12/12.03.24/spikes_rec2.csv` | `derivatives/sub-m012/ses-20240312/sub-m012_ses-20240312_rec-02_spikes.tsv` |
| `data/final/detect_spikes.py` | `code/detect_spikes.py` |

Two kinds of file keep their names:

- scripts and documents, which are named for what they do or describe;
- files that refer to each other by name, such as a BrainVision `.vhdr` header and its `.eeg` data file. Leave them as the acquisition software wrote them, and put them in a folder that is named by this guide.

Guideline: [Name files as a chain of key-value pairs](name-files-as-key-value-pairs.md).

## 7. Move and rename the files

Carry out the table on the copy: create the folders, and move each file to its new path. With more than a few dozen files, do it with a script that reads the two path columns of the table, so that no file is renamed by hand.

Keep the table. It records where every file came from.

## 8. Tidy the tables

Open each file that holds a table, such as a list of subjects, an event list or a table of results, and give them all the same structure:

1. one table per file, starting on the first line;
2. a first line that names every column;
3. one row per observation, and nothing below the last row, such as totals or notes;
4. the same columns in the same order in every file of the same kind;
5. `n/a` in every cell without a value;
6. saved as tab-separated text in UTF-8, with the extension `.tsv`.

In the example, `events rec 2.xlsx` and `spikes_rec2.csv` are saved as `.tsv` files.

Guideline: [Structure tabular files consistently](structure-tabular-files-consistently.md).

## 9. Check the result

The example now looks like this:

```
sub-m012/
  ses-20240312/
    ephys/
      sub-m012_ses-20240312_rec-01_ephys.abf
      sub-m012_ses-20240312_rec-02_ephys.abf
      sub-m012_ses-20240312_rec-02_events.tsv
    image/
      sub-m012_ses-20240312_slice-02_image.tif
  ses-20240319/
    ephys/
      sub-m012_ses-20240319_rec-01_ephys.abf
sub-m013/
  ses-20240314/
    ephys/
      sub-m013_ses-20240314_rec-01_ephys.abf
    image/
      sub-m013_ses-20240314_slice-01_image.tif
derivatives/
  sub-m012/
    ses-20240312/
      sub-m012_ses-20240312_rec-02_spikes.tsv
code/
  detect_spikes.py
```

Go through your own result with these questions. Each guideline has the full check under "How to check".

1. **Characters.** Does any name hold a character other than letters, digits, the hyphen, the underscore and the period? On macOS and Linux this lists such names, and should print nothing:

    ```bash
    find . -name '*[!A-Za-z0-9_.-]*'
    ```

2. **Levels.** Are all folders at one depth named with the same key, or all data type folders, and do the levels come in the same order in every branch?
3. **File names.** Does every data file name consist of key-value pairs and a suffix, and repeat the pair of each subject and session folder it lies in?
4. **Numbers.** Do all values of a numbered key have the same number of digits?
5. **Stages.** Is every computed file under `derivatives/`, and every script under `code/`?
6. **Tables.** Does every table start with a line that names every column, and do all tables of one kind have the same first line?

When the copy passes, it replaces the original.
