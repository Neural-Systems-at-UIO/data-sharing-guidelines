# Tag the cells that need a desktop display

## Recommendation

Give every cell that opens a window the cell tag `skip-execution`: a cell that creates a napari viewer or a Qt widget, or switches matplotlib to a desktop backend with `%matplotlib qt`. Cells that use the window, such as a cell that adds a layer to the viewer, get the tag as well.

Say in the metadata of each notebook which kind it is, as `"notebook_sharing": {"type": "batch"}`, `"interactive"` or `"record"`:

- **batch**: the notebook runs from the first cell to the last without a person, once the tagged cells are left out;
- **interactive**: the notebook needs a person at the display from start to end;
- **record**: the notebook shows how the data was made and reads files that are not shared, so no reader can run it.

## Why

A server, a continuous integration runner and a remote session without a desktop have no display. A cell that opens a window fails there and stops the notebook at that cell.

A program that runs notebooks can leave tagged cells out. Without the tag it cannot tell which cells need a display, and without the type it cannot tell which notebooks can be run at all.

## Applies to

Notebooks that use napari, Qt (PyQt, PySide, pyqtgraph, magicgui), tkinter or another toolkit that draws desktop windows. Figures drawn inline with matplotlib and widgets of `ipywidgets` are shown in the browser and need no tag.

The type applies to every notebook, with or without such cells.

## Example

```python
# cell with the tag `skip-execution`
import napari

viewer = napari.Viewer()
viewer.add_points(positions, size=5, name="cells")
```

## Counter-example

```python
import napari
import pandas as pd

cells = load_session(SESSION)
viewer = napari.Viewer()
```

The cell has no tag and also loads the data. Leaving it out removes `cells`, which every later cell needs, and running it fails where there is no display.

## How to check

A notebook passes when every cell that imports or uses a GUI toolkit has the tag, and the notebook metadata has a type. `nbshare check-gui <folder>` reports untagged cells as `NB201`.

A batch notebook passes when it runs to the end with the tagged cells removed. A record notebook is not run.
