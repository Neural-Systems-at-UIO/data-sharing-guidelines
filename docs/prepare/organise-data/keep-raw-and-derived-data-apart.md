# Keep raw, derived and source data apart

## Recommendation

When a dataset holds more than one of the following, give each its own place at the top of the dataset:

- **Raw data**: the data as acquired, renamed and converted to the file formats of the dataset where that was needed, organised by subject at the root of the dataset.
- **Derived data**: files computed from the raw data, such as filtered signals, segmentations and analysis results, in a folder named `derivatives/`.
- **Source data**: files as the acquisition system wrote them, before they were renamed or converted to another format, in a folder named `sourcedata/`.
- **Code**: the scripts that produced the derived data, in a folder named `code/`.

Organise the content of `derivatives/` by the same recommendations as the raw data.

These are the folder names and the distinctions BIDS uses.

## Why

A reuser has to know which files are measurements and which were computed from them. Someone who repeats or changes the analysis starts from the raw data, and someone who compares results starts from the derived data.

When derived files lie beside the raw files with similar names, the names are the only way to tell them apart, and each lab marks the difference in its own way.

Derived data can be replaced in a new version of the dataset without touching the raw data when the two do not share folders.

## Applies to

Datasets that hold more than one of raw data, derived data, source data and code. A dataset that holds only one of them needs no extra folder for it.

## Example

```
sub-m012/
  ses-20240312/
    sub-m012_ses-20240312_rec-01_ephys.abf
derivatives/
  sub-m012/
    ses-20240312/
      sub-m012_ses-20240312_rec-01_spikes.tsv
code/
  detect_spikes.py
```

## Counter-example

```
sub-m012/
  ses-20240312/
    sub-m012_ses-20240312_rec-01_ephys.abf
    sub-m012_ses-20240312_rec-01_ephys_filtered.mat
    sub-m012_ses-20240312_rec-01_ephys_filtered_v2.mat
    detect_spikes.py
```

The recording, two results of processing it and a script share one folder. Which of the `.mat` files the script wrote, and which one the publication used, can only be guessed from the names.

## How to check

Compare the files with the methods in the data descriptor. The dataset passes when:

1. every file outside `derivatives/`, `sourcedata/` and `code/` is data as acquired, changed at most in name and file format;
2. every file computed from other files of the dataset lies under `derivatives/`;
3. every script lies under `code/`.
