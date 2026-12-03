# Submit metadata

How a data provider hands in the metadata of a dataset: through a form, or directly in the EBRAINS Knowledge Graph.

**Read by:** data providers.

[Capture metadata](../../prepare/capture-metadata/index.md) covers what to record during the experiment. This step is about delivering it.

## What is required

A dataset published through the EBRAINS Knowledge Graph is registered with metadata that complies with openMINDS and is delivered as JSON-LD. The minimal required metadata is extended bibliographic information, the least that is needed to publish a dataset on EBRAINS. The table [minimally required openMINDS properties](https://drive.ebrains.eu/f/3e226ad165054b35b456/) lists it.

## Option 1: the Metadata Wizard

The EBRAINS Metadata Wizard is a form for the minimal required metadata. What is entered, with any files that are uploaded in the form, is sent to the curation team when the form is submitted.

Open the wizard from the step Submit metadata of your dataset in the [EBRAINS curation portal](https://curation.ebrains.eu/my). The link there carries the ticket number of the dataset, which the wizard needs to submit the metadata. If you cannot find your dataset in the portal, write to curation-support@ebrains.eu for the link.

When you have submitted the form, say so on the step Submit metadata in the portal.

## Option 2: the Knowledge Graph

To give more than the minimal metadata, work directly in a private space of the Knowledge Graph. In the private space a provider can upload metadata, work with it, and link it to entries that are already public. Access is given when the curation request is accepted.

| Tool | What it is for |
|---|---|
| Knowledge Graph Editor | A user interface for entering metadata by hand and for checking metadata that was uploaded by a program. It has a basic set of openMINDS templates, which can be extended to the full openMINDS model on request. |
| [fairgraph](https://fairgraph.readthedocs.io/en/stable/) | The recommended Python library for working with the Knowledge Graph from a program: it uploads openMINDS-compliant metadata to the private space and reads existing metadata. |
| [KG Core Python SDK](https://github.com/HumanBrainProject/kg-core-sdks) | A Python package that uploads any JSON-LD document to the private space. For a dataset that is to be published, the documents must comply with openMINDS. |

## The subjects and sessions table

When the step Submit metadata shows a table of subjects and sessions, complete it and save it. The table is filled from the folder you checked; see [Upload data](../upload-data/index.md#check-the-folder). It can still be changed after the step is handed in.
