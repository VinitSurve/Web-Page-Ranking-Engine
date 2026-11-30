# PageRank Explorer

An academic Python implementation and interactive exploration of the **PageRank** algorithm, built for the MCA *Mathematical Foundations with Python* mini-project.

**GitHub Repository:** [https://github.com/VinitSurve/Web-Page-Ranking-Engine](https://github.com/VinitSurve/Web-Page-Ranking-Engine)

---

## Project Overview

PageRank Explorer models a directed network of webpages using linear algebra and Markov-chain theory, computes page importance scores through three mathematically equivalent formulations, analyzes convergence and damping-factor sensitivity, and visualizes the resulting rankings via Matplotlib, NetworkX, a Jupyter notebook, and a Streamlit dashboard.

## Problem Statement

Simple incoming-link counts (in-degree) treat every hyperlink as equal, making rankings vulnerable to low-authority link inflation and ignoring how outgoing link counts dilute a page's endorsement. PageRank resolves this by weighting each incoming link by the source page's own importance divided by its out-degree, while incorporating random teleportation so every page remains reachable.

## Objectives

- Represent webpage hyperlinks cleanly as a validated directed graph (`WebGraph`).
- Construct the **Adjacency**, **Column-Stochastic Transition**, and **Google** matrices from graph data, including dangling-node handling.
- Implement and cross-verify **three PageRank solvers**: Power Iteration, Eigenvector Decomposition, and Linear System Solving.
- Study $L_1$ convergence behavior and sensitivity across damping factors ($d \in \{0.50, 0.65, 0.75, 0.85, 0.95\}$).
- Present reproducible numerical results, publication-ready plots, a comprehensive notebook, and an interactive Streamlit explorer.

## Technologies and Libraries Used

- **Language:** Python 3.13+ (`requires-python = ">=3.13"`)
- **Declared Dependencies (`pyproject.toml`):**
  - `numpy` ($\ge 2.5.5$) — vector/matrix operations, eigenvalues (`eig`), linear solver (`linalg.solve`), $L_1$ norm
  - `networkx` ($\ge 3.7$) — directed graph construction and spring-layout network visualization
  - `matplotlib` ($\ge 3.11.2$) — static charts and high-resolution figures
  - `streamlit` ($\ge 1.67.0$) — interactive web dashboard (`pandas` is included via Streamlit)
- **Development & Testing:** `pytest` ($\ge 9.2.0$), `uv` package/environment manager

## Project Structure

```text
PageRank-Explorer/
├── app.py                                   # Interactive Streamlit dashboard (default d = 0.85)
├── pyproject.toml                           # Project metadata and uv dependency configuration
├── uv.lock                                  # Locked dependency versions
├── README.md                                # Project guide (this file)
├── data/
│   ├── DATA_DICTIONARY.md                   # Schema and validation summary for CampusWeb CSVs
│   ├── links.csv                            # 111 directed hyperlink edges (source, target)
│   └── pages.csv                            # 25 synthetic webpage nodes (page_id, name, category, url)
├── notebooks/
│   └── PageRank_Exploration.ipynb           # Complete mathematical & experimental walkthrough
├── report/
│   ├── DEMO_AND_VIVA.md                     # 5-minute demo script and viva Q&A guide
│   ├── PageRank_Project_Report.md           # Editable academic project report
│   └── PageRank_Project_Report.pdf          # Exported 4-page academic PDF report
├── results/
│   ├── convergence_plot.png                 # L1 convergence history (36 iterations to tol=1e-8)
│   ├── damping_iterations.png               # Iteration counts across damping factors
│   ├── damping_score_comparison.png         # Score trajectories across damping factors
│   ├── method_comparison.csv                # Comparison of all 3 PageRank solvers
│   ├── network_graph.png                    # CampusWeb directed graph sized by PageRank
│   ├── pagerank_distribution.png            # Histogram of PageRank scores
│   ├── pagerank_results.csv                 # Full 25-page ranked results table (d = 0.85)
│   └── pagerank_top10.png                   # Top 10 pages horizontal bar chart
├── src/pagerank_explorer/
│   ├── dataset.py                           # CSV loaders (load_pages, load_links)
│   ├── eigenvector.py                       # Method 2: dominant eigenvector solver
│   ├── experiment_visualization.py          # Damping experiment charts
│   ├── experiments.py                       # Damping sensitivity & rank-comparison sweeps
│   ├── graph.py                             # WebGraph model and link validation
│   ├── linear_system.py                     # Method 3: linear system solver (I - dP)r = (1-d)/N
│   ├── matrix.py                            # Adjacency, column-stochastic transition, and Google matrices
│   ├── models.py                            # Page dataclass
│   ├── pagerank.py                          # Method 1: Power Iteration & PageRankResult
│   └── visualization.py                     # Core NetworkX & Matplotlib figures
└── tests/
    ├── test_eigenvector.py
    ├── test_experiments.py
    ├── test_linear_system.py
    ├── test_matrix.py
    └── test_pagerank.py                     # 33 unit tests validating math & edge cases
```

## Dataset Description

This project uses **CampusWeb**, a **synthetic** directed network of **25 webpages** and **111 directed hyperlinks** across **4 categories** (`Technology`: 10, `Education`: 6, `General`: 6, `Programming`: 3). It contains 0 missing values, 0 duplicate links, 0 self-loops, 0 dangling nodes, and 2 entry-only pages (`P01 Home`, `P23 Faculty Portal`) with 0 incoming links. See [data/DATA_DICTIONARY.md](data/DATA_DICTIONARY.md) for the complete schema and validation summary.

## Mathematical Approach

Under the **Random Surfer Model**, a surfer follows an outgoing link with damping probability $d = 0.85$ or teleports uniformly to any page with probability $1 - d = 0.15$.

Our codebase uses a **column-stochastic** transition matrix $P \in \mathbb{R}^{N \times N}$, where $P_{ij}$ is the probability of moving from source column $j$ to destination row $i$:

$$
P_{ij} = \frac{A_{ji}}{L_j} \quad (L_j > 0), \qquad P_{ij} = \frac{1}{N} \quad (\text{dangling node } L_j = 0)
$$

Combining link transitions with uniform teleportation yields the strictly positive, column-stochastic **Google Matrix**:

$$
G = dP + \frac{1 - d}{N}\mathbf{1}\mathbf{1}^T
$$

## Three PageRank Methods Implemented

1. **Power Iteration (`src/pagerank_explorer/pagerank.py`):** Starts from $\mathbf{r}^{(0)} = \frac{1}{N}\mathbf{1}$ and iterates $\mathbf{r}^{(k+1)} = G\mathbf{r}^{(k)}$ until $\|\mathbf{r}^{(k+1)} - \mathbf{r}^{(k)}\|_1 < 10^{-8}$ (default `max_iterations = 100`).
2. **Eigenvector Method (`src/pagerank_explorer/eigenvector.py`):** Computes eigenpairs of $G$ via `numpy.linalg.eig()`, selects the dominant eigenvector closest to $\lambda = 1$, and normalizes its real absolute values to sum to $1$.
3. **Linear System Method (`src/pagerank_explorer/linear_system.py`):** Rewrites $G\mathbf{r} = \mathbf{r}$ using $\mathbf{1}^T\mathbf{r} = 1$ as $(I - dP)\mathbf{r} = \frac{1-d}{N}\mathbf{1}$ and solves directly using `numpy.linalg.solve()`.

## Setup and Usage with `uv`

### 1. Install Dependencies
```bash
uv sync
```
*(If your local `.venv` already has extra tools such as `ipykernel` installed, use `uv sync --inexact` to keep them.)*

### 2. Run the Test Suite
```bash
uv run pytest
```
All **33 unit tests** verify matrix stochasticity, dangling-node correction, power-iteration convergence, agreement across all three methods, and damping experiments.

### 3. Launch the Streamlit Dashboard
```bash
uv run streamlit run app.py
```

### 4. Execute the Jupyter Notebook
`jupyter`/`ipykernel` are not declared in `pyproject.toml`, so on a fresh machine launch the notebook with `uv`:
```bash
uv run --with jupyter --with ipykernel jupyter notebook notebooks/PageRank_Exploration.ipynb
```

## Results and Visualizations

With default `d = 0.85` and `tolerance = 1e-8`, Power Iteration converges in **36 iterations** (`final L1 diff = 7.22e-09`), and all three solvers produce the **exact same page ranking** (maximum absolute score discrepancy `1.42e-09` between Power Iteration and the two direct solvers):

- **Top 3 Pages:** `P06 Data Science` (`0.070109`), `P05 Artificial Intelligence` (`0.068460`), `P14 Cloud Computing` (`0.067446`).
- **Key Insight:** `P03 Computer Science` has the most raw incoming links (**9**) yet ranks **#4** (`0.060275`), demonstrating that PageRank rewards links from high-authority hubs over sheer link count from low-score portals (`P01`, `P22`, `P23`).

Generated outputs are stored in `results/`:
- Tables: [results/pagerank_results.csv](results/pagerank_results.csv), [results/method_comparison.csv](results/method_comparison.csv)
- Figures: `network_graph.png`, `pagerank_top10.png`, `pagerank_distribution.png`, `convergence_plot.png`, `damping_score_comparison.png`, `damping_iterations.png`

## Limitations

- **Synthetic Small-Scale Data:** CampusWeb has only 25 pages and 111 links with uniform out-degrees (3–7) and no dangling nodes; real web crawls are orders of magnitude larger and noisier.
- **Dense Matrix Solvers:** Building dense $N \times N$ matrices ($O(N^2)$ memory) and using `eig()` / `solve()` ($O(N^3)$ time) works well for educational networks but does not scale to millions of pages without sparse iterative methods.
- **Query Independence:** PageRank measures purely topological authority and does not evaluate keyword relevance, semantic content, or recency.
- **Note on Remote Repository:** The linked GitHub repository currently serves as an empty remote target (`0` commits pushed); the complete implementation resides in this local working tree.
