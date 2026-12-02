---
template: home.html
hide:
  - navigation
  - toc
---

# Data sharing guidelines

Guidelines for data providers: how to prepare a research dataset, and how to publish it through EBRAINS Data and Knowledge Services. The pages are written for people, and are plain enough for programs to read as well.

[Request curation](publish/request-curation/index.md)

## Get started

EBRAINS publishes data of every modality and from every species, and also models and software. To share a dataset, [request curation](publish/request-curation/index.md); a curator then follows the dataset to its release.

Start preparing as early as possible. A dataset that is organised and documented while it is collected takes far less work to publish. For advice, write to curation-support@ebrains.eu.

## Prepare

What to do with the dataset itself. None of it needs a curation request, and most of it is easiest during the project.

- [Ethics and licence](prepare/ethics-and-licence/index.md)

    Ethics approval, consent and de-identification for human data, and a licence for the dataset.

- [Convert data](prepare/convert-data/index.md)

    When to convert a dataset to a community standard such as BIDS or NWB, and how.

- [Organise data](prepare/organise-data/index.md)

    How to arrange the folders and name the files, so that each file can be traced to its subject, session and recording.

- [Capture metadata](prepare/capture-metadata/index.md)

    What to record about the subjects, samples, sessions and recordings, and how to store it.

- [Share notebooks](prepare/share-notebooks/index.md)

    How to share Jupyter notebooks with a dataset, so that they run on another machine.

Decide whether the dataset will be converted to a community standard before organising it. A standard settles part of what the other guidelines cover: BIDS prescribes the folder layout and the file names, and NWB stores the metadata inside the data file. The guidelines on organising data and capturing metadata then apply only to what the standard leaves open.

## Publish

The steps of the EBRAINS process, in the order they are taken.

1. [Request curation](publish/request-curation/index.md)

    Ask the EBRAINS curation team to publish the dataset.

2. [Upload data](publish/upload-data/index.md)

    Get the files of the accepted dataset into EBRAINS storage.

3. [Submit metadata](publish/submit-metadata/index.md)

    Hand in the metadata through a form, or directly in the EBRAINS Knowledge Graph.

4. [Describe the dataset](publish/describe-dataset/index.md)

    Write the data descriptor, which tells a reuser what the dataset contains and how to read its files.

5. [Preview and publish](publish/preview-and-publish/index.md)

    Preview the curated dataset. The data custodian approves its release.

## Models and software

- [Share a model](models-and-software/models.md)

    Register a computational model with EBRAINS and publish it in the Knowledge Graph.

- [Share software](models-and-software/software.md)

    Publish software in the EBRAINS Knowledge Graph.

## About, domains and reference

- [About curation](about/index.md): what curation is, who does it and where the result is published.
- [openMINDS](about/openminds.md), [Services for published data](about/services.md) and [Frequently asked questions](about/faq.md)
- [Domains](domains/index.md): what a data type such as electrophysiology adds to the steps above.
- [Glossary](reference/glossary.md)
- [Metadata fields](reference/metadata-fields.md)
- [File formats](reference/file-formats.md)
