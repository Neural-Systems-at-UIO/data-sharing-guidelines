# Preview and publish

How a curated dataset is checked by its provider and released.

**Read by:** data providers.

## The steps

1. A curator assembles the dataset in the EBRAINS Knowledge Graph from the data, the metadata and the data descriptor.
2. The data provider receives a private URL at which the dataset can be previewed before release.
3. The provider checks the titles, the authors, the abstract and the file listing in the preview.
4. The [data custodian](../../reference/glossary.md#data-custodian) approves the release. The dataset is not released without this approval, and the approval cannot be undone.
5. The dataset is released, and a [DataCite](https://datacite.org/) DOI is created for it.

When the identical data collection already has a DOI from another repository, the curation team recommends using that DOI and not creating a second one.

In the [EBRAINS curation portal](https://curation.ebrains.eu/my), the preview and the approval are on the step Preview and approve dataset for release. The step becomes available when the other steps of the dataset are completed.

After the release the dataset cannot be changed. A change needs a new version of the dataset.

## Release under embargo

A dataset can be released with an embargo. Its description is then findable and it has a citeable DOI, but the data files are not available until the embargo ends. A provider uses this to publish the dataset before the article that reports the results.

## After release

The dataset is findable in the [Knowledge Graph Search](https://search.kg.ebrains.eu/?category=Dataset) and through the Knowledge Graph API. [Services for published data](../../about/services.md) lists the viewers and other services it can be connected to.
