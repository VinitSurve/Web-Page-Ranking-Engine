# PageRank Explorer: Mathematical Foundations and Implementation in Python

**Course:** MCA — Mathematical Foundations with Python (Individual Mini-Project)  
**Repository:** [https://github.com/VinitSurve/Web-Page-Ranking-Engine](https://github.com/VinitSurve/Web-Page-Ranking-Engine)  
**Dataset:** CampusWeb (Synthetic Directed Graph — 25 Pages, 111 Links)

---

## 1. Introduction

### Background and Problem Statement
Modern information retrieval depends on distinguishing high-authority pages from low-value pages inside a hyperlinked web graph. Ranking pages strictly by **raw incoming-link count (in-degree)** treats every link as equal, making rankings vulnerable to low-quality link inflation and ignoring how outgoing link counts dilute endorsement. **PageRank**, introduced by Larry Page and Sergey Brin, resolves this by modelling hyperlink importance recursively: a page is important if other important pages link to it while dividing their endorsement across relatively few outgoing links.

### Motivation, Objectives, and Scope
This individual MCA mini-project bridges graph theory, probability (Markov chains), and numerical linear algebra in Python. Its core objectives are to:

1. Model webpages and directed hyperlinks cleanly as a validated graph structure (`WebGraph`).
2. Construct the **Adjacency**, **Column-Stochastic Transition**, and **Google** matrices from first principles, including dangling-node handling.
3. Implement and compare **three mathematically equivalent PageRank solvers**: Power Iteration, Eigenvector Decomposition, and Linear System Solving.
4. Study $L_1$ convergence rates and sensitivity to the damping factor $d \in \{0.50, 0.65, 0.75, 0.85, 0.95\}$.
5. Deliver reproducible CSV outputs, publication-quality plots, an instructional Jupyter notebook, an automated `pytest` suite, and an interactive Streamlit dashboard.

The project scope uses **CampusWeb**, a clean synthetic network created specifically for mathematical experimentation rather than a live web crawl.

---

## 2. Mathematical Foundations

### Directed Graph and Adjacency Matrix
A web network is modelled as a directed graph $G = (V, E)$ with $N = |V|$ webpages (nodes) and $|E|$ directed hyperlinks (edges). The **Adjacency Matrix** $A \in \{0, 1\}^{N \times N}$ follows the source-row, target-column convention implemented in `create_adjacency_matrix()`:

$$
A_{ij} =
\begin{cases}
1 & \text{if webpage } i \text{ links to webpage } j \\
0 & \text{otherwise}
\end{cases}
$$

Here, row $i$ sums to the **out-degree** $L_i = \sum_j A_{ij}$, and column $j$ sums to the **in-degree** $|In(j)|$.

### Column-Stochastic Transition Matrix and Dangling Nodes
Our implementation uses a **column-stochastic** transition matrix $P \in \mathbb{R}^{N \times N}$, where $P_{ij}$ denotes the probability of moving **from source column $j$ to destination row $i$**:

$$
P_{ij} =
\begin{cases}
\dfrac{A_{ji}}{L_j} & \text{if } L_j > 0 \\[8pt]
\dfrac{1}{N} & \text{if } L_j = 0 \text{ (dangling node)}
\end{cases}
$$

Because $P$ is column-stochastic ($\sum_{i=1}^N P_{ij} = 1$ for every $j$), multiplying $P\mathbf{r}$ on the right accumulates incoming probability into row $i$. Any **dangling node** ($L_j = 0$) would produce an all-zero column and leak probability; replacing zero columns with uniform $1/N$ entries ensures every column still sums to $1$. While the 25-page CampusWeb dataset contains **0 dangling nodes** (out-degrees range from $3$ to $7$), `create_transition_matrix()` handles dangling columns explicitly and is verified by unit tests.

### Random Surfer Model, Damping Factor, Teleportation, and Google Matrix
Under the **Random Surfer Model**, at each step a user either follows a random outgoing link on the current page with **damping probability** $d \in [0, 1)$ (default $d = 0.85$), or **teleports** uniformly to any of the $N$ pages with probability $1 - d = 0.15$. Defining the uniform **Teleportation Matrix** $E = \frac{1}{N}\mathbf{1}\mathbf{1}^T$ yields the **Google Matrix**:

$$
G = dP + (1 - d)E = dP + \frac{1 - d}{N}\mathbf{1}\mathbf{1}^T
$$

Because $P$ and $E$ are column-stochastic and $d < 1$, every entry satisfies $G_{ij} \ge \frac{1-d}{N} > 0$ and every column sums to $1$. By the Perron–Frobenius theorem, $G$ possesses a **unique** positive stationary probability vector $\mathbf{r}$ satisfying $\sum_{i=1}^N r_i = 1$.

### PageRank Equation and Three Solution Formulations
Writing the steady-state condition component-wise gives the classical PageRank equation:

$$
PR(i) = \frac{1 - d}{N} + d \sum_{j \in In(i)} \frac{PR(j)}{L(j)}
$$

This fixed-point relation leads to three numerical algorithms implemented in this project:

1. **Power Iteration:** Starting from $\mathbf{r}^{(0)} = \frac{1}{N}\mathbf{1}$, iterate $\mathbf{r}^{(k+1)} = G\mathbf{r}^{(k)}$ until the $L_1$ norm difference satisfies $\|\mathbf{r}^{(k+1)} - \mathbf{r}^{(k)}\|_1 < \varepsilon$ (default $\varepsilon = 10^{-8}$, `max_iterations = 100`).
2. **Eigenvector Method:** Since stationary scores satisfy $G\mathbf{r} = 1 \cdot \mathbf{r}$, $\mathbf{r}$ is the normalized eigenvector of $G$ associated with the dominant eigenvalue $\lambda_1 = 1$.
3. **Linear System Method:** Using $\mathbf{1}^T\mathbf{r} = 1$, $G\mathbf{r} = \mathbf{r}$ simplifies to $dP\mathbf{r} + \frac{1-d}{N}\mathbf{1} = \mathbf{r}$, giving the nonsingular linear system $(I - dP)\mathbf{r} = \frac{1 - d}{N}\mathbf{1}$.

---

## 3. Dataset and System Design

### CampusWeb Dataset Summary
Programmatic inspection of `data/pages.csv` and `data/links.csv` confirms **25 unique webpages** (`P01`–`P25`) and **111 unique directed hyperlinks**, with **0 null values**, **0 duplicate edges**, **0 self-loops**, and **0 invalid page references**. Pages span **4 categories**: `Technology` (10), `Education` (6), `General` (6), and `Programming` (3). Graph density is $0.1850$ (mean degree $4.44$, reciprocity $0.5405$). NetworkX analysis reveals that CampusWeb is weakly connected (`True`) but **not** strongly connected (`False`): it comprises a **21-node strongly connected core** (`P02`–`P21`, `P24`) plus **4 outer portal singletons** (`P01 Home`, `P23 Faculty Portal`, `P22 Student Portal`, `P25 Learning Resources`), where `P01` and `P23` have $0$ incoming links.

### Modular Architecture and Tools
The codebase follows a clean layered architecture managed with `uv` on **Python 3.13**, using **NumPy**, **Pandas**, **NetworkX**, **Matplotlib**, **Streamlit**, and **pytest**:

| Module / File | Responsibility |
| :--- | :--- |
| `src/pagerank_explorer/models.py` & `dataset.py` | `Page` dataclass validation and CSV loaders (`load_pages`, `load_links`). |
| `src/pagerank_explorer/graph.py` | `WebGraph` container enforcing link referential integrity. |
| `src/pagerank_explorer/matrix.py` | Constructs $A$, column-stochastic $P$ (with dangling-node correction), and $G$. |
| `src/pagerank_explorer/pagerank.py` | Method 1: Power Iteration (`calculate_pagerank`, returning `PageRankResult`). |
| `src/pagerank_explorer/eigenvector.py` | Method 2: Dominant eigenvector solver (`calculate_pagerank_eigenvector`). |
| `src/pagerank_explorer/linear_system.py` | Method 3: Direct linear system solver (`calculate_pagerank_linear_system`). |
| `src/pagerank_explorer/experiments.py` | Multi-damping sweep (`run_damping_experiment`) and rank tracking. |
| `src/pagerank_explorer/visualization.py` & `experiment_visualization.py` | NetworkX/Matplotlib plots saved to `results/`. |
| `app.py` & `tests/` | Interactive Streamlit dashboard (`d = 0.85`) and 33 `pytest` unit tests. |

---

## 4. Implementation Details

- **Power Iteration (`pagerank.py`):** Builds `G = create_google_matrix(graph, damping)`, initializes `rank_vector = np.ones(N) / N`, computes `new_rank_vector = G @ rank_vector`, tracks `np.linalg.norm(..., ord=1)` in `convergence_history`, and stops once `difference < 1e-8` (within `max_iterations = 100`).
- **Eigenvector Method (`eigenvector.py`):** Calls `np.linalg.eig(G)`, locates the eigenvalue closest to $1$ via `np.argmin(np.abs(eigenvalues - 1))`, extracts the real component, enforces nonnegativity with `np.abs()`, and divides by `rank_vector.sum()` so scores form a probability vector.
- **Linear System Method (`linear_system.py`):** Forms `A_sys = np.eye(N) - damping * P` and `b_sys = np.ones(N) * ((1 - damping) / N)` and computes `np.linalg.solve(A_sys, b_sys)`. Because $\|dP\|_1 = d < 1$, $(I - dP)$ is strictly column diagonally dominant and guaranteed invertible.
- **Damping Experiments (`experiments.py`):** Validates $0 \le d < 1$ (raising `ValueError` otherwise) and runs Power Iteration across `[0.50, 0.65, 0.75, 0.85, 0.95]`.

---

## 5. Results and Discussion

### PageRank Rankings on CampusWeb ($d = 0.85$)
Power Iteration converges in **36 iterations** with final $L_1$ difference $7.22 \times 10^{-9}$ and score sum $1.000000$. Table 1 highlights the Top 10 and Bottom 5 pages from `results/pagerank_results.csv`:

| Rank | Page ID | Page Name | Category | In-Links | Out-Links | PageRank Score |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `P06` | Data Science | Technology | 7 | 4 | **0.070109** |
| 2 | `P05` | Artificial Intelligence | Technology | 7 | 4 | **0.068460** |
| 3 | `P14` | Cloud Computing | Technology | 6 | 5 | **0.067446** |
| 4 | `P03` | Computer Science | Education | 9 | 7 | **0.060275** |
| 5 | `P12` | Algorithms | Education | 7 | 4 | **0.059965** |
| 6 | `P19` | Blockchain | Technology | 5 | 4 | **0.056901** |
| 7 | `P21` | Research Portal | General | 6 | 5 | **0.053008** |
| 8 | `P07` | Machine Learning | Technology | 4 | 4 | **0.051938** |
| 9 | `P13` | Statistics | Education | 5 | 4 | **0.050923** |
| 10 | `P15` | Cybersecurity | Technology | 4 | 4 | **0.047181** |
| ... | ... | ... | ... | ... | ... | ... |
| 21 | `P16` | Software Engineering | Education | 4 | 4 | **0.021947** |
| 22 | `P25` | Learning Resources | General | 2 | 5 | **0.008213** |
| 23 | `P22` | Student Portal | General | 1 | 5 | **0.007020** |
| 24 | `P23` | Faculty Portal | General | 0 | 5 | **0.006000** |
| 25 | `P01` | Home | General | 0 | 5 | **0.006000** |

**Key Topological Insight:** Even though `P03 Computer Science` has the highest raw in-degree (**9**), it ranks **#4** (`0.060275`) because three of its incoming links come from low-score outer portals (`P01`, `P22`, `P23`). Meanwhile, `P06 Data Science` (`0.070109`), `P05 Artificial Intelligence` (`0.068460`), `P14 Cloud Computing` (`0.067446`), and even 4-in-link `P07 Machine Learning` (#8, `0.051938`) receive concentrated endorsements from high-ranking `Technology` hubs with low out-degrees ($4$–$5$). Zero-in-degree portals `P01` and `P23` receive strictly the teleportation floor $(1 - 0.85) / 25 = 0.006000$.

![CampusWeb Directed Network Graph](../results/network_graph.png)
*Figure 1: CampusWeb directed network colored by category and sized by PageRank score ($d = 0.85$), showing the tightly linked Technology core and smaller General outer portals.*

![Top 10 Pages by PageRank](../results/pagerank_top10.png)
*Figure 2: Horizontal bar chart of the top 10 ranked CampusWeb pages, illustrating Technology (6 of top 10) and Education (3 of top 10) leadership.*

### Comparison of the Three PageRank Methods
All three implementations produce the **identical ranking order across all 25 pages** (`results/method_comparison.csv`):

| Method | Iterations | Fixed-Point Residual $\|G\mathbf{r}-\mathbf{r}\|_1$ | Max Abs Diff vs. Power Iteration | Max Abs Diff vs. Linear System |
| :--- | :---: | :---: | :---: | :---: |
| Power Iteration | 36 | $4.55 \times 10^{-9}$ | $0.00$ | $1.42 \times 10^{-9}$ |
| Eigenvector Method | Direct (`eig`) | $8.57 \times 10^{-16}$ | $1.42 \times 10^{-9}$ | $1.04 \times 10^{-16}$ |
| Linear System Method | Direct (`solve`) | $1.38 \times 10^{-16}$ | $1.42 \times 10^{-9}$ | $0.00$ |

Tiny numerical discrepancies ($\sim 10^{-9}$) arise solely because Power Iteration terminates once step changes drop below `1e-8`, whereas direct matrix solvers achieve IEEE-754 double-precision accuracy ($\sim 10^{-16}$).

### Convergence Behaviour and Damping Factor Experiment
In Figure 3, the $L_1$ difference decays linearly on a logarithmic vertical scale because convergence rate is governed by the Google Matrix's second eigenvalue magnitude $|\lambda_2(G)| = 0.630507$, reaching $7.22 \times 10^{-9}$ at iteration 36.

![Power Iteration Convergence Plot](../results/convergence_plot.png)
*Figure 3: Semilogarithmic convergence curve showing geometric decay of the $L_1$ vector difference below the $10^{-8}$ tolerance threshold at iteration 36.*

Testing $d \in \{0.50, 0.65, 0.75, 0.85, 0.95\}$ confirms two major effects (Figure 4):

1. **Iterations rise monotonically with $d$:** `17 -> 23 -> 28 -> 36 -> 47` iterations, reflecting $|\lambda_2(G)| = d|\lambda_2(P)|$ growing from $0.3709$ ($d=0.50$) to $0.7047$ ($d=0.95$).
2. **Rankings shift from raw degree to core link structure:** At $d = 0.50$, high-in-degree `P03 Computer Science` holds **Rank #1** (`0.057212`). As $d$ increases toward $0.95$, multi-hop hyperlink prestige dominates: `P14 Cloud Computing` climbs from **#5 to #1** (`0.076807`), `P19 Blockchain` rises **#7 to #4**, and `P07 Machine Learning` rises **#12 to #8**, while `P03` falls to **#6** and portal floors `(1-d)/25` drop tenfold from `0.0200` to `0.0020`.

![PageRank Scores vs Damping Factor](../results/damping_score_comparison.png)
*Figure 4: PageRank trajectories for top pages across damping factors $0.50$–$0.95$, highlighting `P14 Cloud Computing` overtaking `P06 Data Science` at $d=0.95$ while `P03 Computer Science` declines.*

---

## 6. Limitations

1. **Synthetic Small-Scale Dataset:** CampusWeb consists of 25 curated pages and 111 links with bounded out-degrees (3–7) and zero dangling nodes; real web graphs are vastly larger, sparser, noisier, and heavily populated with dead ends.
2. **Sensitivity to Graph Topology:** Four outer portals (`P01`, `P22`, `P23`, `P25`) lie outside the 21-node strongly connected core and depend entirely on teleportation for nonzero rank.
3. **Dense Matrix Complexity:** Constructing explicit $N \times N$ matrices ($O(N^2)$ memory) and calling `np.linalg.eig()` or `np.linalg.solve()` ($O(N^3)$ time) is clean for educational networks but infeasible at web scale without sparse Power Iteration.
4. **Random Surfer & Query-Independence Assumptions:** Classical PageRank assumes uniform link selection and uniform teleportation regardless of user intent, anchor context, or page freshness, so real search systems combine it with content relevance and anti-spam signals.

---

## 7. Conclusion

PageRank Explorer demonstrates how linear algebra and Markov chains solve recursive network ranking cleanly in Python. Cross-verifying **Power Iteration**, **Eigenvector Decomposition**, and **Linear System Solving** on CampusWeb confirms that all three methods converge to the identical ranking (`P06 Data Science` #1 at $d = 0.85$) within $1.42 \times 10^{-9}$, while damping experiments clearly illustrate the balance between topological depth and numerical convergence speed.
