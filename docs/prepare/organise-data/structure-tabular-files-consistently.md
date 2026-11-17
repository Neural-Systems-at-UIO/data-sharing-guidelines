# Structure tabular files consistently

## Recommendation

Give every file that holds a table the same structure:

- one table per file, starting on the first line;
- a first line that names every column;
- one row per observation, with nothing below the last row such as totals or notes;
- the same columns, with the same names and in the same order, in every file of the same kind;
- one code for a missing value throughout the dataset. BIDS uses `n/a`.

Save the table as plain text with tab-separated values (`.tsv`) in UTF-8 encoding, the form BIDS prescribes for tabular data.

## Why

A program reads all files of a kind with one call when they share a structure. A file with a missing header, a second table further down or an extra column needs a rule of its own, and a reuser finds that out only when the reading fails or gives wrong numbers.

An empty cell does not say whether the value was not measured, does not apply or is zero. One stated code removes the doubt.

Information that a spreadsheet carries in cell colour, merged cells or comments is lost when the table is read by a program or saved as text.

## Applies to

Every tabular file in a dataset: tables of subjects and sessions, event lists, measurement tables and analysis results. A table stored inside a file of a standard format, such as NWB, follows that format.

## Example

`sub-m012_ses-20240312_rec-01_events.tsv`:

```
onset	duration	stimulus
0.50	0.10	tone
1.75	0.10	n/a
3.00	0.10	light
```

## Counter-example

A spreadsheet saved as text:

```
Recording 1, 12 March
0.5	0.1	tone
1.75	0.1
3	0.1	light

Mean	0.1
```

The first line is a title, not the column names, so a program takes it as the header or as data. The second row has an empty cell with no stated meaning. The line `Mean` is not an observation and would be read as one.

## How to check

Open a selection of representative files of each tabular kind. The dataset passes when:

1. the first line of every file names every column;
2. all files of one kind have the same first line;
3. no cell is empty;
4. no line holds anything other than the header or one observation.
