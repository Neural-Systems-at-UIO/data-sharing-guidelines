# Share a model

How to register a computational model with EBRAINS and publish it in the Knowledge Graph.

**Read by:** model developers.

## 1. Start early

A model can be registered long before it is published. Once it is registered, the EBRAINS tools can keep track of its simulations and share them with collaborators.

## 2. Create or choose a collab

Model curation is managed in a collab, a workspace of the EBRAINS Collaboratory. The members of the collab, its team, are the people who can view or edit the model's metadata before publication.

Use a new collab for each model or one collab for several models; both work. A collab is also a place to store simulation results, to document the model and to provide tutorials as Jupyter notebooks.

## 3. Upload the code

Keep the model code and its configuration files in an online Git repository, for example on GitHub. The repository may be private while the model is developed and must be public when the model is published.

The code can instead be uploaded to the Drive of the collab or to bucket storage. Code in the Drive is copied to a read-only bucket by the curators when the model is published.

## 4. Submit the metadata

Use the Model Catalog app in the collab:

1. In the collab, click "+ Create".
2. In the "Create Page" form, give the page a title such as "Model Catalog", select "Community App" and click "Create".
3. Find the "Model Catalog" app in the list, click "Select" and then "Save & View".

The app shows a table of the models and validation tests of the collab, which is empty the first time. Click "+", fill in the form and click "Add model". As the model develops, register new versions of the code and new parameterisations with "Add new version".

Without the app: fill in the [EBRAINS Curation Request Form](https://nettskjema.no/a/386195), and the curation team sends further instructions by e-mail.

## 5. Provide a reference dataset

When the model is ready to be published, share a dataset with the simulation results that the model produces, by the steps for datasets on these pages. The dataset is linked to the model, and helps anyone who tries to reuse the model.

A "Reproducible" badge is planned for models that have a reference dataset and whose simulation results an EBRAINS curator has reproduced.

## 6. Request publication, preview and publish

Until publication is requested, only the members of the collab can see the model entry, in the Model Catalog app or with the Model Validation Python client. After publication the model appears in the [public search](https://search.kg.ebrains.eu/?category=Model) and gets a DOI.

To request publication, contact [EBRAINS support](https://ebrains.eu/support) with the name of the collab and the name or ID of the model. The curators then check that:

- the description gives enough context to understand the purpose and the use of the model;
- the code repository has a licence file that states the conditions for reusing the code;
- the model has a version identifier, such as `v1.0`. For a model in a Git repository the identifier is the name of a tag or release.

The curators also take a snapshot of the code:

- a public Git repository is archived in [Software Heritage](https://www.softwareheritage.org/), through the updateSWH extension;
- code in a bucket or in the Drive of a collab is copied, read-only, to a public container in the EBRAINS repository.

The developer then receives a preview of the model entry as it will appear in the Knowledge Graph Search, can ask for changes, and approves the publication.
