# Upload data

How to get the files of an accepted dataset into EBRAINS storage.

**Read by:** data providers.

## Before uploading

Organise the data, because files cannot be moved or renamed after the upload. EBRAINS does not ask for one particular standard, but it does require that the data is organised consistently and precisely. [Organise data](../../prepare/organise-data/index.md) says how. Two older documents cover the same ground:

- the infographic [EBRAINS Data Organisation](https://drive.ebrains.eu/lib/f5cf4964-f095-49bd-8c34-e4ffda05a497/file/ebrains-infographic-data-organisation.pdf/);
- the [guidelines on data organization](https://drive.ebrains.eu/smart-link/25299f04-c4e5-4028-8f5f-3b8208f9a532/) on the EBRAINS Drive.

Put a short README in the top folder that describes the layout. For a BIDS dataset, run the BIDS validator and send the result to your curator.

## Check the folder

Check the folder in the [EBRAINS curation portal](https://curation.ebrains.eu/my) before uploading it, so that your curator can review the layout while it can still be changed:

1. On the step Check your folder, choose the folder you will upload. The browser sends the names and sizes of the files to the portal, which checks them.
2. Fix the problems marked "Fix before upload" in the folder, and choose the folder again.
3. Wait for your curator to confirm the listing before you upload.

Choosing a folder hands the step to your curator.

## Where the data is stored

A dataset gets a storage bucket when it is accepted for sharing; see [Request curation](../request-curation/index.md). EBRAINS stores the data at the FENIX supercomputing centres in Europe, as secure long-term storage.

## Ways to upload

| Way | Use it for | How |
|---|---|---|
| Drag and drop | Smaller datasets with a moderate number of files | Use the Collab bucket of the dataset, which takes files by drag and drop. |
| Sync tool | Folders of 1 GB or more | Run the Python or the MATLAB tool that the step Submit data in the curation portal shows, with the commands for your bucket. After an interruption, run it again: it sends only what is missing. |
| Python script | Larger datasets, or datasets with many files | Run the [upload script](https://github.com/eapapp/ebrains-data-storage/tree/main/data-proxy). It asks for what it needs as it runs, so no programming is required. |

## After uploading

Tell your curator on the step Submit data that the upload is complete.

## Data that is already stored elsewhere

When the data collection already lies in another repository, EBRAINS may link to that repository, and nothing is uploaded.
