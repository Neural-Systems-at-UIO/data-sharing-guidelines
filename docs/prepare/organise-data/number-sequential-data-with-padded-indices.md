# Number sequential data with padded indices

## Recommendation

Give things that come in a sequence, such as the recordings of a session, the runs of a task or the sections of a brain, a number that is their position in the sequence. Write the number with leading zeros, so that every value of the same key has the same number of digits throughout the dataset: `rec-01` to `rec-12`, not `rec-1` to `rec-12`.

Choose the number of digits from the longest sequence in the dataset.

## Why

File listings and most programs sort names character by character. Without leading zeros `rec-10` sorts before `rec-2`, so the files are listed, and often read, in an order that is not the order of acquisition. With the same number of digits everywhere, the order of the names is the order of the sequence.

BIDS recommends zero padding for the same reason.

## Applies to

Every value that is a position in a sequence. An identifier that is a name, such as the animal number a lab already uses, stays as the lab writes it.

## Example

```
sub-m012_ses-20240312_rec-01_ephys.abf
sub-m012_ses-20240312_rec-02_ephys.abf
sub-m012_ses-20240312_rec-10_ephys.abf
```

## Counter-example

```
sub-m012_ses-20240312_rec-1_ephys.abf
sub-m012_ses-20240312_rec-10_ephys.abf
sub-m012_ses-20240312_rec-2_ephys.abf
```

This is the order in which a file listing shows the three files. The tenth recording comes before the second.

## How to check

For every key whose values are numbers, list the values. The dataset passes when all values of the key have the same number of digits.
