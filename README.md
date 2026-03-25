# Armenian-Language Books from ARAM

This repository contains a dataset of **metadata records for Armenian-language books** collected from ARAM — Association pour la recherche et l'archivage de la mémoire arménienne.

The dataset was compiled for **Open Data Armenia** as part of its broader effort to identify, collect, document, and preserve Armenian cultural heritage across international archives, libraries, and digital collections.


## Data Source

**Source:** ARAM — Association pour la recherche et l'archivage de la mémoire arménienne  
**Platform:** https://webaram.com

ARAM is the reference institution in France for Armenian diaspora archives. It has undertaken a major digitization effort covering books, newspapers, identity documents, iconographies, and other materials related to Armenian history and memory, with a particular focus on the Armenian community in France.

This repository focuses on records from the **Biblio / Books** section, specifically items filtered by **Armenian language**.

## Dataset Contents

The dataset contains **metadata only**.  
It does **not** reproduce the original books or their digitized content.

Each row describes one ARAM record and may include:

- title
- year of publication
- author or creator
- number of pages
- editor's city
- URL to PDF (for digitized books)
- URL to original record on webaram.com

## Main Data Files

`aram_armenian_books.csv`  
`aram_armenian_books.jsonl`

## Methodology

The dataset was collected by scraping the ARAM public website, filtering the books catalogue by Armenian language (`langues-biblio=armenien`).

The extraction workflow includes:

- pagination through all list pages
- detail page scraping for each book record
- metadata normalization and cleaning
- export to CSV and JSONL (UTF-8, Armenian script preserved)

## Project Context

This dataset was prepared for **Open Data Armenia** in order to support the documentation of Armenian historical and cultural heritage represented in global digital collections.

## Suggested Use Cases

This dataset may support research in:

- Armenian diaspora history and publishing
- Armenian studies and Armenology
- digital humanities
- archival discovery and heritage mapping
- history of the Armenian community in France

## Data Rights and Attribution

This repository contains **metadata only** collected from the ARAM public website.

Please see [DATA_RIGHTS.md](DATA_RIGHTS.md) for the attribution and rights statement.
