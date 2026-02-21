zenodo-scripts
==============

Scripts to interact with Zenodo/Invenio using it's API. So far only one script to delete drafts.

Setup
-----

Install requirements:

```bash
pip install -r requirements.txt
```

Setup secrets in `.env`:

```
ZENODO_URL=https://zenodo.org
ZENODO_TOKEN=supersecret
```

Usage
-----

```bash
python scripts/delete_drafts.py  # delete all unsubmitted drafts
```
