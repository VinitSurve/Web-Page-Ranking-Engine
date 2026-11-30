# Five-Minute Live Demo Script & Viva Preparation Guide

**Project:** PageRank Explorer — Mathematical Foundations with Python  
**Format:** Individual MCA Mini-Project (Single-Presenter Walkthrough)

---

## Part A: Five-Minute Live Demonstration Script

### Pre-Demo Checklist (2 Minutes Before Presenting)
1. Open terminal in the project root (`PageRank-Explorer/`) and ensure tests pass:
   ```bash
   uv run --no-sync pytest
   ```
   *(On a fresh machine, run `uv sync` followed by `uv run pytest`.)*
2. Start the Streamlit dashboard in Terminal Tab 1 so it is already loaded in your browser:
   ```bash
   uv run --no-sync streamlit run app.py
   ```
3. Have **three tabs** ready:
   - **Browser Tab 1:** Streamlit app (`http://localhost:8501`)
   - **IDE / Jupyter Tab 2:** `notebooks/PageRank_Exploration.ipynb` (already executed, with outputs visible)
   - **File Explorer / Preview Tab 3:** `results/pagerank_results.csv`, `results/method_comparison.csv`, and `results/*.png`

---

### Minute-by-Minute Timeline

#### 0:00–0:30 — Introduction and Problem Statement
- **Action:** Show `README.md` or the top header of the Streamlit dashboard (`PageRank Explorer`).
- **On Screen:** Project title, overview, and `About CampusWeb` / Problem description.
- **What to Say:**
  > "Hello everyone. My MCA mini-project is **PageRank Explorer**. The problem it addresses is how to measure the true importance of webpages in a directed network. Simply counting incoming links fails because it treats every link equally—10 links from low-authority pages would beat 2 links from major hubs. PageRank solves this recursively: a page is important if other important pages link to it while sharing their vote across relatively few outgoing links."
- **Expected Output:** Clear framing of the problem and motivation.

#### 0:30–1:00 — Dataset and Directed Graph
- **Action:** Briefly display `data/pages.csv`, `data/links.csv` (or `data/DATA_DICTIONARY.md`), and `results/network_graph.png`.
- **On Screen:** CampusWeb 25-page node table, directed edge list, and the category-colored NetworkX graph.
- **What to Say:**
  > "For reproducible experimentation, I use **CampusWeb**, a synthetic directed graph of **25 pages** and **111 directed hyperlinks** across **4 categories**: Technology, Education, General, and Programming. In `WebGraph`, every page is a node and every `(source, target)` row is a directed link. Notice in the network graph that the Technology and Education pages form a tightly linked 21-node core, while four General portal pages—like `Home` and `Faculty Portal`—sit on the outside with zero incoming links."
- **Expected Output:** Visual confirmation of the 25 nodes, 111 edges, and 4 color-coded categories.

#### 1:00–2:00 — Mathematical Foundation and Matrices
- **Action:** Switch to `notebooks/PageRank_Exploration.ipynb` (Sections 2.5–2.8 & Section 4) and briefly highlight `src/pagerank_explorer/matrix.py`.
- **On Screen:** Column-stochastic transition matrix formula $P_{ij} = A_{ji}/L_j$, Google Matrix $G = dP + \frac{1-d}{N}\mathbf{1}\mathbf{1}^T$, and the $6 \times 6$ CampusWeb submatrices + $25 \times 25$ heatmaps.
- **What to Say:**
  > "Mathematically, PageRank models a **Random Surfer** who follows an outgoing link with damping probability $d = 0.85$ or teleports uniformly to any page with probability $1 - d = 0.15$. In `matrix.py`, we build the adjacency matrix $A$, then convert it into a **column-stochastic transition matrix** $P$, where columns are source pages, rows are destinations, and every column sums to 1. If a page were a dangling node with zero out-links, our code replaces its column with uniform $1/N$ entries. Blending $P$ with uniform teleportation produces the strictly positive Google Matrix $G$."
- **Expected Output:** Column sums verified to `1.0` (`max deviation 2.22e-16`), and heatmaps clearly contrasting sparse $A$ vs. positive $G$.

#### 2:00–3:00 — Three PageRank Methods and Comparison
- **Action:** Scroll to **Section 8** of `notebooks/PageRank_Exploration.ipynb` or open `results/method_comparison.csv`.
- **On Screen:** Side-by-side comparison table of Power Iteration, Eigenvector Method, and Linear System Method, plus `results/convergence_plot.png`.
- **What to Say:**
  > "I implemented three mathematically equivalent ways to compute PageRank:
  > 1. **Power Iteration** (`pagerank.py`), which starts with uniform $1/25 = 0.04$ scores and iterates $\mathbf{r}^{(k+1)} = G\mathbf{r}^{(k)}$ until the $L_1$ difference drops below $10^{-8}$—converging in **36 iterations** (`7.22e-09`).
  > 2. **Eigenvector Method** (`eigenvector.py`), which computes the dominant eigenvector of $G$ for eigenvalue $\lambda = 1$ using `np.linalg.eig()`.
  > 3. **Linear System Method** (`linear_system.py`), which solves $(I - dP)\mathbf{r} = \frac{1-d}{N}\mathbf{1}$ directly using `np.linalg.solve()`.
  > All three methods produce the **exact same page ranking**, differing in numerical scores by at most `1.42e-09` due to the iteration stopping threshold."
- **Expected Output:** `method_comparison.csv` showing identical top page `P06 Data Science` (`0.070109`), `36` iterations, and residuals $\le 4.55 \times 10^{-9}$.

#### 3:00–4:00 — Streamlit Dashboard and Rankings
- **Action:** Switch to Browser Tab 1 (`http://localhost:8501`). Point out Overview Metrics (`25`, `111`, `0.04000`, `36`), filter categories using the multiselect, inspect the Top 10 bar chart and Ranking Table, then use the **Explore an Individual Page** dropdown to compare `Data Science` (`P06`) vs. `Computer Science` (`P03`).
- **On Screen:** Live Streamlit UI updating charts and individual page connections (`←` incoming, `→` outgoing).
- **What to Say:**
  > "Here is the interactive Streamlit dashboard built in `app.py`. At the top, it reports 25 pages, 111 links, converged status at $d = 0.85$ in 36 iterations, and total score `1.000000`. We can filter dynamically by category and inspect individual pages. Notice a key insight: **`Computer Science` (`P03`) has the most incoming links (9), yet ranks #4 (`0.060275`)**, whereas **`Data Science` (`P06`) ranks #1 (`0.070109`)** with 7 incoming links. Looking at the incoming connections explains why: `Computer Science` gets three weak links from outer portals (`Home`, `Student Portal`, `Faculty Portal` at `0.006`–`0.007`), while `Data Science` receives high-weight votes from `Artificial Intelligence`, `Machine Learning`, and `Statistics`."
- **Expected Output:** Live filtered tables and `P06` (#1) vs `P03` (#4) link breakdowns visible in the UI.

#### 4:00–4:45 — Damping Factor Experiment
- **Action:** Switch to **Section 9** of `notebooks/PageRank_Exploration.ipynb` (or open `results/damping_score_comparison.png` and `results/damping_iterations.png`).
- **On Screen:** Damping sweep table (`d = 0.50, 0.65, 0.75, 0.85, 0.95`), line plot of top-5 scores, and iteration bar chart.
- **What to Say:**
  > "Next, `experiments.py` tests five damping factors from `0.50` to `0.95`. First, convergence slows monotonically as $d$ increases—jumping from **17 iterations** at $d=0.50$ to **47 iterations** at $d=0.95$ because the subdominant eigenvalue grows proportionally to $d$. Second, rankings shift meaningfully: at low damping ($0.50$), teleportation keeps raw link count dominant so `Computer Science` is #1. As $d$ increases to $0.95$, multi-hop link prestige takes over and **`Cloud Computing` (`P14`) climbs from #5 all the way to #1**."
- **Expected Output:** Iteration bar chart (`17, 23, 28, 36, 47`) and crossing trajectories in `damping_score_comparison.png`.

#### 4:45–5:00 — Conclusion
- **Action:** Briefly run `uv run --no-sync pytest` in terminal (takes ~0.06s) or show Section 10/11 of the notebook.
- **On Screen:** `33 passed in 0.06s` and Project Summary.
- **What to Say:**
  > "To conclude, PageRank Explorer verifies the equivalence of iterative, spectral, and linear-system PageRank formulations, backed by 33 passing unit tests, a full notebook, and an interactive Streamlit dashboard. Thank you—I am ready for your questions."
- **Expected Output:** `33 passed`.

---

### Backup Plan (If Live Streamlit or Notebook Fails During Demo)
1. **If Streamlit fails to start or port is busy:** Open `results/pagerank_results.csv`, `results/pagerank_top10.png`, and `results/network_graph.png` directly—they contain the exact rankings and charts shown in `app.py` (`d = 0.85`).
2. **If Jupyter refuses to execute live cells:** Open `notebooks/PageRank_Exploration.ipynb` in read-only/preview mode (all 31 code cells already store verified saved outputs and inline plots) or open `report/PageRank_Project_Report.pdf` to walk through the equations, tables, and 4 embedded figures seamlessly.
3. **If a terminal command fails due to environment paths:** Use `.venv/bin/python -m pytest` and `.venv/bin/streamlit run app.py` directly from the project root.

---

## Part B: Viva Preparation Questions and Answers

### Core Concept & Project Questions (Q1–Q32)

**Q1. Why do we need PageRank instead of just counting incoming links?**
**Ans:** Raw incoming-link counting treats every link equally, so many weak links from isolated pages can outrank fewer links from authoritative hubs, and it ignores how many outgoing links split a voter's endorsement. PageRank weights each link by the source page's own rank divided by its out-degree.

**Q2. What exact problem is PageRank Explorer solving?**
**Ans:** Given a directed network of webpages (`data/pages.csv` and `data/links.csv`), it computes a stationary importance score for every node, compares three numerical solution methods (Power Iteration, Eigenvector, Linear System), validates mathematical invariants, and studies convergence and damping sensitivity.

**Q3. What is a directed graph?**
**Ans:** A directed graph (digraph) $G = (V, E)$ is a set of vertices $V$ and ordered edges $(u, v) \in E$, where an edge points from source $u$ to target $v$ without implying a reverse edge $(v, u)$.

**Q4. What do nodes and edges represent in our project?**
**Ans:** In `WebGraph`, each **node** represents one of the 25 CampusWeb webpages (`Page` objects with `page_id`, `name`, `category`, `url`), and each **directed edge** represents one of the 111 hyperlinks `(source, target)` from `links.csv`.

**Q5. How is the Adjacency Matrix defined in `src/pagerank_explorer/matrix.py`?**
**Ans:** `create_adjacency_matrix()` builds an integer $N \times N$ matrix $A$ where `A[source_index, target_index] = 1` if `source` links to `target`, and `0` otherwise. Row sums give out-degrees and column sums give in-degrees.

**Q6. How is the Transition Matrix constructed, and which stochastic convention do we use?**
**Ans:** `create_transition_matrix()` uses a **column-stochastic** convention: $P_{ij} = \text{probability of moving from column } j \text{ (source) to row } i \text{ (target)}$. For each non-dangling source $j$ with out-degree $L_j > 0$, `matrix[target_index, source_index] = 1 / L_j`, so every column sums to `1.0`.

**Q7. Why use a column-stochastic matrix instead of a row-stochastic one?**
**Ans:** With a column-stochastic matrix $P$, PageRank scores stay as a standard column vector $\mathbf{r}$ and updates take the natural linear-algebra form $\mathbf{r}^{(k+1)} = G\mathbf{r}^{(k)}$ (rather than row-vector left multiplication $\mathbf{r}^T G$).

**Q8. What is the Google Matrix?**
**Ans:** Built in `create_google_matrix()`, it is $G = dP + (1 - d)E$, where $E = \frac{1}{N}\mathbf{1}\mathbf{1}^T$ is the uniform $N \times N$ teleportation matrix ($1/25 = 0.04$ everywhere for CampusWeb). Every entry of $G$ is strictly positive ($\ge (1-d)/N = 0.006$ at $d=0.85$), and every column sums to `1.0`.

**Q9. What is the damping factor $d$ and why is `0.85` the default?**
**Ans:** The damping factor $d \in [0, 1)$ is the probability that the surfer follows an outgoing link rather than teleporting. `0.85` is standard in literature (roughly 6–7 clicks between random jumps), balancing structural accuracy with fast convergence (36 iterations on CampusWeb).

**Q10. What is teleportation and why is it necessary?**
**Ans:** Teleportation occurs with probability $1 - d$ ($15\%$ at $d=0.85$): the surfer jumps uniformly to any page with probability $1/N$. It prevents surfers from getting trapped in closed cycles (spider traps) and ensures even unreachable nodes (like `P01 Home` and `P23 Faculty Portal`, which have 0 in-links) receive nonzero rank.

**Q11. Explain the Random Surfer Model.**
**Ans:** It models a hypothetical web user who starts on a random page and repeatedly flips a biased coin: with probability $d$ they click a random outgoing hyperlink on the current page ($1/L_j$ each), and with probability $1-d$ they teleport to any page ($1/N$ each). The long-run visit fraction for each page is its PageRank.

**Q12. What is a dangling node, and how does our code handle it?**
**Ans:** A dangling node has out-degree $0$ (no outgoing links). Left untreated, its column in $P$ would be all zeros, leaking probability. `create_transition_matrix()` detects `out_degree == 0` and assigns uniform `1 / number_of_pages` across that column. CampusWeb itself has **0 dangling nodes** (out-degrees are 3–7), and `tests/test_matrix.py` verifies dangling handling on a 3-node test graph.

**Q13. How does Power Iteration work in `src/pagerank_explorer/pagerank.py`?**
**Ans:** `calculate_pagerank()` initializes `rank_vector = np.ones(N) / N`, multiplies `new_rank_vector = google_matrix @ rank_vector` up to `max_iterations = 100`, computes the $L_1$ difference at each step, logs it in `convergence_history`, and stops when `difference < tolerance` (`1e-8`).

**Q14. What are eigenvalues and eigenvectors?**
**Ans:** For a square matrix $G$, a nonzero vector $\mathbf{v}$ is an eigenvector with eigenvalue $\lambda$ if $G\mathbf{v} = \lambda \mathbf{v}$—multiplying by $G$ only scales $\mathbf{v}$ by $\lambda$.

**Q15. How does the Eigenvector Method compute PageRank in `eigenvector.py`?**
**Ans:** Since the stationary vector satisfies $G\mathbf{r} = 1 \cdot \mathbf{r}$, `calculate_pagerank_eigenvector()` calls `np.linalg.eig(google_matrix)`, finds the index where `np.abs(eigenvalues - 1)` is minimized, takes the real part and absolute values (`np.abs` handles sign inversion), and normalizes by `rank_vector.sum()`.

**Q16. How does the Linear System Method work in `linear_system.py`?**
**Ans:** Starting from $\mathbf{r} = G\mathbf{r} = dP\mathbf{r} + \frac{1-d}{N}\mathbf{1}\mathbf{1}^T\mathbf{r}$ and using $\mathbf{1}^T\mathbf{r} = 1$, we get $(I - dP)\mathbf{r} = \frac{1-d}{N}\mathbf{1}$. `calculate_pagerank_linear_system()` forms `I - damping * P` and solves directly via `np.linalg.solve()`.

**Q17. What are convergence and tolerance?**
**Ans:** Convergence means the iterative scores have stabilized ($\mathbf{r}^{(k+1)} \approx \mathbf{r}^{(k)}$). Tolerance (`1e-8`) is the stopping threshold on consecutive vector differences; tighter tolerance gives closer agreement to the exact solution at the cost of more iterations.

**Q18. What is the $L_1$ norm and why do we use it?**
**Ans:** For vector difference $\Delta = \mathbf{r}^{(k+1)} - \mathbf{r}^{(k)}$, the $L_1$ norm is $\|\Delta\|_1 = \sum_{i=1}^N |\Delta_i|$ (`np.linalg.norm(..., ord=1)`). Since PageRank vectors are probability distributions summing to 1, the $L_1$ norm directly measures total probability mass redistributed in that iteration.

**Q19. Why is NumPy used as the core computation engine?**
**Ans:** NumPy provides contiguous double-precision arrays (`ndarray`), vectorized matrix-vector multiplication (`@`), $L_1$ norms (`np.linalg.norm`), eigendecomposition (`np.linalg.eig`), and direct linear solving (`np.linalg.solve`) concisely and efficiently.

**Q20. What role does NetworkX play in the project?**
**Ans:** `visualization.py` uses `networkx.DiGraph` and `nx.spring_layout(seed=42, k=2.0, iterations=250)` to position and draw the directed graph (`results/network_graph.png`). In the notebook, NetworkX also verifies density (`0.1850`), weak/strong connectivity, reciprocity (`0.5405`), and strongly connected components.

**Q21. Where is Pandas used in the project?**
**Ans:** Pandas is used in `app.py` for interactive charting (`st.bar_chart` on top 10 pages), in `notebooks/PageRank_Exploration.ipynb` for CSV inspection, degree analysis, and ranking/method comparison tables, and when generating `results/*.csv`. (Core library modules under `src/pagerank_explorer/` intentionally rely on `csv` + `NumPy` rather than Pandas.)

**Q22. How is Matplotlib used?**
**Ans:** `visualization.py` and `experiment_visualization.py` use Matplotlib to produce all 6 saved figures: the network graph, top-10 horizontal bar chart, score histogram, semilog convergence plot, damping score trajectories, and damping iteration bar chart.

**Q23. What does the Streamlit dashboard (`app.py`) provide?**
**Ans:** `app.py` loads CampusWeb via `@st.cache_data`, computes default PageRank (`d = 0.85`), displays dataset overview and convergence metrics, supports multiselect category filtering, plots the top-10 bar chart, renders a formatted ranking table, and lets users inspect any page's exact incoming and outgoing connections.

**Q24. Explain the design and properties of the CampusWeb dataset.**
**Ans:** CampusWeb is a synthetic 25-node, 111-edge directed graph across 4 categories (`Technology`: 10, `Education`: 6, `General`: 6, `Programming`: 3). It has 0 nulls, 0 duplicates, 0 self-loops, 0 dangling nodes, and 2 zero-in-degree portals (`P01 Home`, `P23 Faculty Portal`). It has 5 SCCs: a 21-page connected core plus 4 outer portal singletons (`P01`, `P22`, `P23`, `P25`).

**Q25. Summarize the main ranking results at $d = 0.85$.**
**Ans:** Top 3 pages are `P06 Data Science` (`0.070109`), `P05 Artificial Intelligence` (`0.068460`), and `P14 Cloud Computing` (`0.067446`). Meanwhile, `P03 Computer Science` (9 incoming links) ranks #4 (`0.060275`), and `P01 Home` and `P23 Faculty Portal` tie at the bottom (`0.006000`).

**Q26. Why does `P03 Computer Science` rank #4 despite having the most incoming links (9)?**
**Ans:** Three of `P03`'s 9 incoming links come from low-score outer portals (`P01`, `P22`, `P23`), which pass only `0.0010`–`0.0012` each. By contrast, `P06 Data Science` receives links from high-scoring `Technology` and `Statistics` pages that each split their score across only 4–5 outgoing links.

**Q27. Why do `P01 Home` and `P23 Faculty Portal` both score `0.006000`?**
**Ans:** Both have 0 incoming links, so the incoming sum in the PageRank equation is `0`, leaving strictly the teleportation baseline `(1 - d) / N = (1 - 0.85) / 25 = 0.006000`.

**Q28. What are the key limitations of this project?**
**Ans:** (1) CampusWeb is a small synthetic 25-node dataset without dangling nodes; (2) our dense $N \times N$ matrices ($O(N^2)$ space) and `eig`/`solve` ($O(N^3)$ time) do not scale to web-scale graphs; (3) PageRank ignores text/query relevance, recency, and semantic meaning; (4) the uniform random surfer assumption oversimplifies real browsing.

**Q29. Compare the three PageRank algorithms implemented.**
**Ans:** Power Iteration is iterative and tolerance-controlled (`36` steps to `< 1e-8`), generalizing naturally to sparse large graphs ($O(k|E|)$). Eigenvector Decomposition solves all $N$ eigenpairs densely ($O(N^3)$) via `np.linalg.eig()`. Linear System Solving solves $(I - dP)\mathbf{r} = \frac{1-d}{N}\mathbf{1}$ directly via `np.linalg.solve()` ($O(N^3)$ dense) to machine precision ($\sim 10^{-16}$).

**Q30. Why do all three methods produce approximately equivalent results?**
**Ans:** Because $G$ is strictly positive and column-stochastic for $d < 1$, the Perron–Frobenius theorem guarantees a unique stationary vector $\mathbf{r}$ with $\sum r_i = 1$. All three methods solve that exact same mathematical equation; the tiny `1.42e-09` difference between Power Iteration and the two direct solvers occurs only because Power Iteration stops once consecutive step differences drop below `1e-8`.

**Q31. How are the results validated automatically in code?**
**Ans:** The `tests/` directory contains **33 `pytest` unit tests** verifying dangling-node column uniformity, stochastic column sums, positivity, sum-to-1, fixed-point equation $G\mathbf{r} = \mathbf{r}$, convergence history length, equivalence across all three solvers (`atol=1e-8`), linear-system residual, and damping-experiment validation (`0 <= d < 1`).

**Q32. Why does the damping experiment change both iterations and rankings?**
**Ans:** Higher $d$ increases the Google Matrix's subdominant eigenvalue $|\lambda_2(G)| = d|\lambda_2(P)|$ (from `0.3709` at `d=0.50` to `0.7047` at `d=0.95`), slowing convergence from **17** to **47** iterations, while shifting score weight from uniform teleportation toward deep link hubs (lifting `P14 Cloud Computing` from #5 to #1).

---

### Challenging Faculty Follow-Up Questions (F1–F10)

**F1. Why is $(I - dP)$ guaranteed to be invertible in the Linear System Method?**
**Ans:** Every column of $P$ has nonnegative entries summing to 1, so $\|dP\|_1 = d < 1$ whenever $0 \le d < 1$. Hence $(I - dP)$ is strictly column diagonally dominant (and all eigenvalues of $dP$ have magnitude $\le d < 1$, so $1$ is never an eigenvalue of $dP$), ensuring $\det(I - dP) \ne 0$ and a unique solution.

**F2. Why did the Eigenvector Method use `np.abs(np.real(eigenvectors[:, dominant_index]))`?**
**Ans:** Numerical eigensolvers like `np.linalg.eig` return complex data types and unit-length eigenvectors whose sign can be flipped ($-\mathbf{v}$ is also an eigenvector). Because the dominant Perron–Frobenius eigenvector of a positive matrix $G$ is real and strictly same-signed, taking `np.real` and `np.abs` flips any negative sign safely before normalizing to sum to 1.

**F3. Notice `matrix.py` checks `dangling_nodes` inside BOTH `create_transition_matrix()` and `create_google_matrix()`. Why does that not cause an error?**
**Ans:** Because `create_transition_matrix()` already replaces zero columns with $1/N$, `transition_matrix.sum(axis=0) == 0` inside `create_google_matrix()` is a defensive no-op (`all False`) when called normally, guaranteeing $G$ remains stochastic even if a transition matrix were modified.

**F4. What happens mathematically if you set $d = 1.0$ on CampusWeb?**
**Ans:** At $d = 1.0$, teleportation disappears ($G = P$). Because CampusWeb has 4 outer portals (`P01`, `P22`, `P23`, `P25`) with no paths returning to them from the 21-node core, $P$ is reducible and those 4 nodes drop to `0.0` PageRank—and `(I - P)` becomes singular (`run_damping_experiment` explicitly rejects `d = 1.0` with `ValueError`).

**F5. Why is the convergence plot a nearly straight line on a semilogarithmic scale?**
**Ans:** In Power Iteration, the error shrinks asymptotically by a factor of $|\lambda_2(G)|$ per iteration ($e_{k} \propto |\lambda_2|^k$). Taking $\log_{10}$ turns geometric decay into a straight line of slope $\log_{10}(0.630507) \approx -0.200$ per iteration—about one order of magnitude every 5 steps.

**F6. How does `compare_damping_rankings()` break ties when two pages have equal scores, such as `P01` and `P23` (`0.006000`)?**
**Ans:** It uses `np.argsort(scores)[::-1]`, which orders tied scores by descending array index (`P23` at index 23 receives rank 24, and `P01` at index 0 receives rank 25), ensuring every damping column holds unique integer ranks `1..25` (verified in `tests/test_experiments.py`).

**F7. In `test_pagerank.py`, why is `G @ r` compared to `r` with `atol=1e-8` instead of exact `0`?**
**Ans:** Power iteration stops when $\|\mathbf{r}^{(k+1)} - \mathbf{r}^{(k)}\|_1 < 10^{-8}$ (at iteration 36, the step difference is `7.22e-09` and fixed-point residual $\|G\mathbf{r} - \mathbf{r}\|_1$ is `4.55e-09`), whereas direct solvers reach floating-point precision (`~1e-16`).

**F8. If CampusWeb grew to 10 million webpages, which of your three implemented methods would fail first and how would you adapt it?**
**Ans:** Both `np.linalg.eig()` and dense `np.linalg.solve()` would crash immediately because a $10^7 \times 10^7$ dense float64 matrix requires ~800 TB of RAM ($O(N^2)$) and $O(N^3)$ operations. You would keep Power Iteration, store $P$ as a sparse CSR/CSC matrix (`scipy.sparse`), and compute the rank-1 teleportation + dangling-node terms implicitly as scalar additions instead of building dense $E$ or $G$ matrices.

**F9. How could you make PageRank topic-sensitive or personalized for CampusWeb?**
**Ans:** Replace the uniform teleportation vector $\frac{1}{N}\mathbf{1}$ with a non-uniform personalization vector $\mathbf{v}$ ($\sum v_i = 1$) concentrated on a chosen category—for instance, placing weight only on `Education` pages—so surfers jump preferentially to educational hubs.

**F10. Does `pyproject.toml` include Jupyter/ipykernel for running the notebook on a fresh machine?**
**Ans:** Currently `pyproject.toml` lists runtime dependencies (`matplotlib`, `networkx`, `numpy`, `streamlit`) and `pytest` in `[dependency-groups].dev`, while `ipykernel` was added locally to `.venv`. So on a fresh machine, `uv sync` prepares the app and test suite immediately, and the notebook is launched via `uv run --with jupyter --with ipykernel jupyter notebook notebooks/PageRank_Exploration.ipynb`.
