# Separate data types into folders

## Recommendation

When a dataset holds more than one data type, such as electrophysiology recordings and microscopy images, put the files of each data type in a folder of their own, named for the data type.

- Place the data type folders at the innermost level: inside the session folder, or inside the subject folder when there are no sessions. Do not place them above the subject level.
- Name the folder with the term BIDS uses where BIDS has one for the data type, such as `anat`, `func`, `eeg` or `micr`. Otherwise use one short lower-case English term, such as `ephys` or `image`.
- Use the same folder name for the same data type throughout the dataset.

A dataset with a single data type needs no data type folders.

## Why

A reuser often wants one data type only. With a data type level in the same place in every session, one pattern such as `sub-*/ses-*/ephys/*` selects those files and nothing else.

Files of different data types are read by different software. A folder that mixes them has to be filtered by file name or extension before it can be read.

Data type folders above the subject level split the data of one subject across branches of the hierarchy, so that nothing shows in one place what was recorded from that subject.

## Applies to

Datasets with more than one data type whose layout is not set by a standard. Where BIDS covers the data types, follow the BIDS layout.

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
Electrophysiology/
  sub-m012/
    ses-20240312/
      sub-m012_ses-20240312_rec-01_ephys.abf
images/
  sub-m012/
    sub-m012_ses-20240312_slice-02_image.tif
```

The data of `sub-m012` lies in two branches. The two branches have different levels below the subject, and the data type folders are named by two schemes: a capitalised full word and a lower-case plural.

## How to check

The dataset passes when:

1. the data type folders are the innermost folder level in every branch;
2. each data type has one folder name, spelled the same way everywhere;
3. the files in a data type folder all belong to that data type, judged by their suffixes and extensions.
