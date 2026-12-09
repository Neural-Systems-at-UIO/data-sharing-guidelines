# List only the packages the notebooks import

## Recommendation

Write the environment file by hand. List the packages that the notebooks and their helper modules import, and the packages that open and run the notebooks (`jupyterlab`, `ipykernel`). Give each a lower bound, such as `pandas>=2.2`.

Do not list:

- packages that were installed as dependencies of the listed ones;
- exact versions (`pandas==2.3.1`) or conda build strings (`libgcc-ng=13.2.0=h807b86a_5`);
- packages that exist for one operating system only, or for NVIDIA GPUs.

## Why

The output of `pip freeze` or `conda env export` lists every package that is installed on one machine, each at the exact version, and for conda the exact build, that this machine has. Some of them do not exist for another operating system, such as `nvidia-cublas-cu12`, which has no file for macOS. The installer then stops and installs nothing.

When the file lists only what the notebooks import, the installer chooses the dependencies that fit the machine it runs on.

## Applies to

Every environment file that is shared: `requirements.txt`, `environment.yml` and `pixi.toml`. Exact versions belong in a lock file; see [Record the exact versions in a lock file](record-the-exact-versions-in-a-lock-file.md).

The exception is a record notebook, which shows how the data was made and reads files that are not shared; see [Tag the cells that need a desktop display](tag-the-cells-that-need-a-desktop-display.md). No reader can run it, so leave out the packages that only record notebooks import. They are packages of the step that made the data, such as the software of a microscope, and need not install on Linux, macOS and Windows.

## Example

```
matplotlib>=3.9
pandas>=2.2
scanpy>=1.11

jupyterlab>=4.2
ipykernel>=6.29
```

## Counter-example

```
aiohappyeyeballs==2.6.1
aiohttp==3.12.15
...
nvidia-cublas-cu12==12.8.4.1
nvidia-cudnn-cu12==9.10.2.21
...
triton==3.4.0
```

A file of several hundred lines, exported on a Linux machine with a GPU. On a Mac, pip finds no `nvidia-cublas-cu12` and no `triton` for macOS and installs none of the packages.

## How to check

List the imports of the notebooks and compare them with the file. `nbshare imports <folder>` prints the packages the notebooks import. The file passes when:

1. every listed package is imported by a batch or interactive notebook or a helper module, or is needed to open and run notebooks;
2. no entry has an exact version or a build string;
3. no entry is specific to one operating system or to GPUs.

`nbshare lint-env` reports 2 and 3 for a conda environment file as `ENV002` to `ENV006`.
