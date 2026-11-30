# CampusWeb Data Dictionary

## 1. Overview

The **CampusWeb** dataset is a **synthetic** directed web-graph dataset created for the *PageRank Explorer* mini-project. It models an educational and technology-oriented campus portal network so that PageRank algorithms, matrix transformations, convergence diagnostics, and damping-factor sensitivity can be studied deterministically.

> **Synthetic Disclosure:** CampusWeb is artificially constructed for academic experimentation. URLs under `https://campusweb.example/...` are placeholder identifiers and do not represent a real web crawl or live university websites.

The dataset is stored as two UTF-8 CSV files under `data/`:

- `data/pages.csv` — Node (webpage) metadata table (**25 rows**, **4 columns**).
- `data/links.csv` — Directed edge (hyperlink) table (**111 rows**, **2 columns**).

---

## 2. Entity–Relationship Structure

- **Node (`pages.csv`):** Each row represents one distinct webpage in the CampusWeb network, uniquely identified by `page_id` (`P01` through `P25`).
- **Directed Edge (`links.csv`):** Each row `(source, target)` represents a **directed** hyperlink pointing **from** webpage `source` **to** webpage `target`. A link `P01 -> P02` does not imply `P02 -> P01` unless `(P02, P01)` also appears explicitly.
- **Referential Integrity:** Both `links.source` and `links.target` act as foreign keys referencing `pages.page_id`. When loading the dataset, [`WebGraph._validate_links()`](../src/pagerank_explorer/graph.py#L13-L21) enforces that every `source` and `target` matches a valid `page_id` and raises `ValueError` otherwise.
- **Multi-edges / Duplicate Links:** None exist; every `(source, target)` pair in `links.csv` is unique.

---

## 3. File 1: `data/pages.csv`

| Column Name | Data Type | Required | Description | Example Value | Constraints & Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `page_id` | `string` | Yes | Unique short identifier for the webpage (used as node key and matrix index mapping). | `P01` | Non-empty, non-whitespace; unique across all 25 rows (`P01`–`P25`). Enforced by [`Page`](../src/pagerank_explorer/models.py#L4-L19). |
| `name` | `string` | Yes | Human-readable title of the webpage displayed in tables, charts, and Streamlit UI. | `Home` | Non-empty, non-whitespace; unique across all 25 rows. Enforced by [`Page`](../src/pagerank_explorer/models.py#L4-L19). |
| `category` | `string` | Yes | Thematic group of the webpage used for color coding and Streamlit filtering. | `General` | Non-empty, non-whitespace; takes one of 4 values: `Technology` (10), `Education` (6), `General` (6), `Programming` (3). |
| `url` | `string` | Yes (in CSV) | Synthetic canonical URL associated with the webpage. | `https://campusweb.example/home` | Required column header in [`load_pages()`](../src/pagerank_explorer/dataset.py#L7-L23); defaults to `""` if `Page` is constructed directly in Python. Unique across all 25 rows. |

### Category Breakdown (`pages.csv`)

| Category | Page Count | Pages |
| :--- | :---: | :--- |
| `Technology` | 10 | `P05` Artificial Intelligence, `P06` Data Science, `P07` Machine Learning, `P08` Database Systems, `P10` Operating Systems, `P11` Computer Networks, `P14` Cloud Computing, `P15` Cybersecurity, `P19` Blockchain, `P20` Computer Graphics |
| `Education` | 6 | `P02` Mathematics, `P03` Computer Science, `P12` Algorithms, `P13` Statistics, `P16` Software Engineering, `P18` Data Structures |
| `General` | 6 | `P01` Home, `P21` Research Portal, `P22` Student Portal, `P23` Faculty Portal, `P24` Project Showcase, `P25` Learning Resources |
| `Programming` | 3 | `P04` Python Programming, `P09` Web Development, `P17` Mobile Development |

---

## 4. File 2: `data/links.csv`

| Column Name | Data Type | Required | Description | Example Value | Constraints & Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `source` | `string` | Yes | Identifier (`page_id`) of the origin webpage containing the outgoing hyperlink. | `P01` | Must match an existing `page_id` in `pages.csv` (validated by `WebGraph`). No nulls or whitespace issues. |
| `target` | `string` | Yes | Identifier (`page_id`) of the destination webpage receiving the incoming hyperlink. | `P02` | Must match an existing `page_id` in `pages.csv` (validated by `WebGraph`). No self-loops (`source == target`) or duplicate `(source, target)` rows. |

---

## 5. Programmatic Dataset Validation Summary

All checks below were executed directly against `data/pages.csv` and `data/links.csv` using Python and Pandas:

| Validation Check | Result |
| :--- | :--- |
| Total pages (`pages.csv` rows) | **25** |
| Total directed links (`links.csv` rows) | **111** |
| Missing / null values in `pages.csv` or `links.csv` | **0** |
| Leading / trailing whitespace issues | **0** |
| Duplicate `page_id`, `name`, or `url` values | **0** |
| Invalid `source` or `target` references | **0** |
| Duplicate `(source, target)` edges | **0** |
| Self-loops (`source == target`) | **0** |
| Dangling nodes (`out_degree == 0`) | **0** (out-degree range: **3** to **7**) |
| Zero-in-degree nodes (`in_degree == 0`) | **2** (`P01` Home, `P23` Faculty Portal) |
| Graph density ($|E| / (N(N - 1))$) | **0.1850** (`111 / 600`) |
| Average in-degree / out-degree | **4.44** |
| Weakly connected / Strongly connected | Weakly connected: **Yes**; Strongly connected: **No** (5 SCCs: a 21-node core + 4 outer portal singletons `P01`, `P22`, `P23`, `P25`) |
| Overall reciprocity / Average clustering | Reciprocity: **0.5405**; Avg. clustering: **0.3259** |

**Data Quality Conclusion:** Both CSV files are clean, referentially consistent, and defect-free. No modifications were needed.
