# Save what is made by hand to a file

## Recommendation

When a value is made by hand in a notebook, such as a region drawn in a viewer, points that were clicked or a threshold chosen by eye:

1. write the value to a file in the same cell, which has the tag `skip-execution`;
2. read the value from the file in the next cell, which has no tag, and work from there;
3. commit the file with the notebooks, for example as JSON in a folder `manual_results/`;
4. draw the figure for the publication from the saved value with a plotting library such as matplotlib, not as a screenshot of the viewer.

## Why

A value that exists only in the memory of a running viewer is gone when the viewer closes. Nobody else can repeat the notebook, and the author cannot repeat it either without drawing the region again, slightly differently.

With the value in a file, every cell after the viewer runs without the viewer, and gives the same numbers and the same figure each time.

## Applies to

Every result of the notebooks that depends on an action in a graphical interface. A viewer that is only used to look at data needs no saved value.

## Example

```python
# cell with the tag `skip-execution`
drawn = viewer.layers["region"].data[0]
save_manual_result(f"region_{SESSION}", drawn.tolist())
```

```python
region = np.array(load_manual_result(f"region_{SESSION}"))
inside = Path(region).contains_points(positions)
```

## Counter-example

```python
region = viewer.layers["region"].data[0]
inside = Path(region).contains_points(positions)
```

The count of cells inside the region depends on a polygon that is stored nowhere. The cell cannot run without the viewer, and no reader gets the published number.

## How to check

Remove the cells tagged `skip-execution` and run the notebook. It passes when it runs to the end and gives the published figures and numbers.

`nbshare check-gui <folder>` reports a cell without the tag that uses a value taken from a GUI object as `NB202`.
