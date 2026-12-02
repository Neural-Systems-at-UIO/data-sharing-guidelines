# Install with pip unless a package needs conda

## Recommendation

Share a `requirements.txt` and install with pip when every package the notebooks need has a file on PyPI that installs on Linux, macOS and Windows.

Use conda packages only when a package the notebooks need:

- is not on PyPI;
- has no wheel for one of the three operating systems; or
- needs a library or a program that pip does not install, such as R or a command-line tool.

In that case take every package from the channel `conda-forge`, and do not list the channel `defaults`. Say in the README which package made conda necessary.

## Why

Every Python installation has pip, so a reader of a `requirements.txt` needs no further tool. An environment that needs conda asks the reader to install conda, mamba or pixi first.

An environment that lists both `defaults` and `conda-forge` takes each package from whichever channel has priority, and the two channels build their compiled packages separately.

## Applies to

Python notebooks. NumPy, pandas, SciPy, scikit-image, matplotlib and napari are among the packages with wheels for the three operating systems.

## Example

With pip, a `requirements.txt`:

```
pandas>=2.2
napari[pyqt6]>=0.5
```

With conda, the dependencies of a `pixi.toml`, and one sentence in the README: "The notebooks call R through `rpy2`, and pip does not install R."

```toml
[workspace]
channels = ["conda-forge"]
platforms = ["linux-64", "osx-arm64", "win-64"]

[dependencies]
python = "3.12.*"
pandas = ">=2.2"
r-base = ">=4.3"
rpy2 = ">=3.5"
```

## Counter-example

```yaml
channels:
  - conda-forge
  - defaults
dependencies:
  - python=3.12.11
  - pip=25.1.1
  - pip:
      - pandas==2.3.1
      - scanpy==1.11.4
```

conda installs Python and pip, and pip installs everything else. The reader needs conda, and gets nothing from it that pip and a `requirements.txt` would not give.

## How to check

Look each package up on PyPI: the files of a release are listed under "Download files". pip is enough when every package has a wheel for Linux, macOS and Windows, or a wheel for any platform (`py3-none-any`).

For a conda environment file, `nbshare lint-env --online` does this lookup for the packages under `pip:` (`ENV102`, `ENV103`) and looks the conda packages up in their channels (`ENV101`). `ENV001` reports the channel `defaults`.
