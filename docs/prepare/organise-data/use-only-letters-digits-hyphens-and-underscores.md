# Use only letters, digits, hyphens and underscores in names

## Recommendation

Write every folder and file name with the letters `A` to `Z` and `a` to `z`, the digits `0` to `9`, the hyphen and the underscore, and a period before the file extension.

- Do not use spaces, accented or non-Latin letters, or other punctuation such as parentheses, commas and ampersands.
- Use English for the generic terms in a name.
- Write an identifier with letters and digits only. The hyphen and the underscore are separators: the hyphen joins a key to its value and the underscore separates key-value pairs.
- Do not let two identifiers differ only in upper and lower case, such as `M12` and `m12`.
- Keep identifiers as short as they can be while each stays unique within the dataset.

## Why

A space has to be quoted or escaped in a command line and is written as `%20` in a URL, so a name with spaces changes its form between the places it is used.

An accented letter can be stored as different byte sequences on different systems. Two names that look the same on screen then do not compare as equal, and a file list made on one computer does not match the files on another.

Some file systems ignore the case of letters. On those, `M12` and `m12` are the same name, so two folders that differ only in case cannot both be stored.

A hyphen or an underscore inside an identifier makes the name ambiguous: `sub-m-12` could be read as the key `sub` with the value `m`, followed by something else.

English terms can be read by the widest group of reusers.

## Applies to

Every folder and file name in a dataset, except names set by a standard and the names of files that refer to each other by name, which stay as the acquisition software wrote them.

## Example

```
sub-m012_ses-20240312_rec-01_ephys.abf
```

## Counter-example

```
Maus 12 (männlich), Sitzung 2.abf
sub-M12_ses-1_ephys.abf
sub-m12_ses-1_ephys.abf
```

The first name has spaces, parentheses, a comma, an accented letter and German terms. The second and third differ only in the case of one letter, so they cannot lie in the same folder on a file system that ignores case.

## How to check

List every folder and file name in the dataset. The dataset passes when:

1. every name matches `^[A-Za-z0-9_.-]+$`;
2. no two names in the same folder are equal after all letters are changed to lower case;
3. no two values of the same key are equal after all letters are changed to lower case.
