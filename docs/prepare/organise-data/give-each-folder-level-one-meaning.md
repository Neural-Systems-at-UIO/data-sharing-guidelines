# Give each folder level one meaning

## Recommendation

Let every level of the folder hierarchy stand for one kind of thing the data is grouped by: subject, session, data type. Name each folder at a level for one instance of that thing, as a key-value pair such as `sub-m012` or `ses-20240312`.

- Use the same levels in the same order in every branch: subject, then session, then data type.
- Add a level only when it distinguishes something. Leave out the session level when no subject has more than one session. When at least one subject has several, use the session level for all subjects.
- Leave out a level whose folders would each hold a single file. The file name already carries what the folder would say.
- Do not use levels that say where the data is stored or how finished it is, such as `data/`, `new/` or `final/`.

The hierarchy is then as flat as possible and as deep as needed.

## Why

A reader finds everything recorded from one subject under one folder, and everything from one session under one folder inside it.

A program can describe the whole dataset with one pattern, such as `sub-*/ses-*/ephys/*`. When two branches order their levels differently, no single pattern covers both, and each branch needs its own rule.

A level that distinguishes nothing lengthens every path and tells the reader nothing. A folder that holds only folders is not such a level when it stands for a subject or a session: `sub-m012/` holding only `ses-*/` folders says which sessions belong to that subject.

## Applies to

Datasets whose data type is not covered by a standard that sets the folder layout. Where BIDS covers the data type, follow the BIDS layout, which keeps the data type folder also when it holds one file.

A dataset that is not grouped by subject uses the things it is grouped by, such as sample or brain region, by the same rule.

## Example

```
sub-m012/
  ses-20240312/
    ephys/
    image/
  ses-20240319/
    ephys/
sub-m013/
  ses-20240314/
    ephys/
    image/
```

## Counter-example

```
data/
  final/
    Mouse 12/
      ephys/
        12.03.24/
        19.03.24/
    Mouse 13/
      14.03.24/
        ephys/
        image/
```

`data/` and `final/` each hold one folder and distinguish nothing. `Mouse 12/` is divided by data type and then by day, and `Mouse 13/` by day and then by data type, so the recordings of the two animals are found by two different paths.

## How to check

List the folders at each depth of the hierarchy. The dataset passes when:

1. all folders at one depth are named with the same key, or are all data type folders;
2. the levels come in the same order under every branch;
3. no level is named for a storage location or a state of the work;
4. no level consists of folders that each hold a single file.
