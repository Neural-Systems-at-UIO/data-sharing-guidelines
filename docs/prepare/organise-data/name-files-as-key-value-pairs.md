# Name files as a chain of key-value pairs

## Recommendation

Build every file name from the things that identify the file, each written as a key-value pair, followed by one word for what the file contains:

```
<key>-<value>_<key>-<value>_<suffix>.<extension>
```

For example `sub-m012_ses-20240312_rec-02_ephys.abf`.

- A key is a short generic term in lower-case English, such as `sub` for subject, `ses` for session or `rec` for recording. Use the key BIDS defines where BIDS has one for the concept (`sub`, `ses`, `run`, `sample`); the [BIDS entity list](https://bids-specification.readthedocs.io/en/stable/appendices/entities.html) names them.
- A value is the identifier the lab uses for that subject, session or recording, written with letters and digits only.
- A hyphen joins a key to its value, and an underscore separates the pairs. Neither character is used anywhere else in the name.
- The pairs come in the order of the folder hierarchy, outermost first. A file repeats the pair of every subject and session folder it lies in.
- Files of the same kind have the same keys in the same order.
- The suffix is one generic term for the kind of data, such as `ephys`, `image` or `events`.

## Why

A file name built this way identifies the file without its folder. A file copied out of `sub-m012/ses-20240312/` still says which subject and session it belongs to, and the files of one subject can be collected into a file bundle in the EBRAINS Knowledge Graph by matching `sub-m012` in the names.

A program can read the name without a rule written for the dataset: splitting on the underscore gives the pairs, and splitting each pair on the hyphen gives the key and the value.

The grammar is the one BIDS uses for its file names, so a reader who knows BIDS can read the names, and converting the dataset to BIDS later is a renaming of keys and suffixes.

## Applies to

Datasets whose data type is not covered by a standard that sets the file names. Where BIDS covers the data type, follow BIDS itself, which also fixes the keys, their order and the suffixes.

The recommendation is for data files. Scripts and documents are named for what they do or describe.

Leave the names of files that refer to each other by name as the acquisition software wrote them, such as a BrainVision `.vhdr` header and its `.eeg` data file, and put them in a folder named by this recommendation.

## Example

```
sub-m012/
  ses-20240312/
    ephys/
      sub-m012_ses-20240312_rec-01_ephys.abf
      sub-m012_ses-20240312_rec-02_ephys.abf
    image/
      sub-m012_ses-20240312_slice-02_image.tif
```

## Counter-example

```
Mouse 12/
  12.03.24/
    recording1.abf
    rec_2 (final).abf
    Slice2 image.tif
```

`recording1.abf` exists in every session folder, so a copy of it outside its folder cannot be traced to an animal or a day. The two recordings are named by two different schemes, so no single pattern finds all recordings. The underscore in `rec_2` separates a term from its number, while elsewhere it would separate two terms, so a program cannot tell which parts of a name belong together.

## How to check

List every file name in the dataset. The dataset passes when:

1. every name matches `^([a-z]+-[A-Za-z0-9]+_)+[a-z]+\.[A-Za-z0-9.]+$`;
2. all files with the same suffix have the same keys in the same order;
3. every file name contains the key-value pair of each subject and session folder it lies in, with the same value.
