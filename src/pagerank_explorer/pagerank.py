import numpy as np

from dataclasses import dataclass

from pagerank_explorer.graph import WebGraph
from pagerank_explorer.matrix import create_google_matrix


@dataclass
class PageRankResult:
    scores: np.ndarray
    iterations: int
    converged: bool
    convergence_history: list[float]


# Compute PageRank iteratively via Power Iteration until L1 change falls below tolerance.
def calculate_pagerank(
    graph: WebGraph,
    damping: float = 0.85,
    tolerance: float = 1e-8,
    max_iterations: int = 100,
) -> PageRankResult:

    number_of_pages = graph.number_of_pages

    google_matrix = create_google_matrix(graph, damping)

    rank_vector = np.ones(number_of_pages) / number_of_pages

    convergence_history = []

    converged = False

    for iteration in range(max_iterations):

        new_rank_vector = google_matrix @ rank_vector

        difference = np.linalg.norm(
            new_rank_vector - rank_vector,
            ord=1,
        )

        convergence_history.append(difference)

        rank_vector = new_rank_vector

        if difference < tolerance:
            converged = True
            break

    return PageRankResult(
        scores=rank_vector,
        iterations=iteration + 1,
        converged=converged,
        convergence_history=convergence_history,
    )