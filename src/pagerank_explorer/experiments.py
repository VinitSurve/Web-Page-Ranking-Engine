
from dataclasses import dataclass

import numpy as np

from pagerank_explorer.graph import WebGraph
from pagerank_explorer.pagerank import calculate_pagerank


@dataclass
class DampingExperimentResult:
    damping_factor: float
    scores: np.ndarray
    iterations: int
    converged: bool


# Run PageRank across multiple damping factors to compare scores and convergence speed.
def run_damping_experiment(
    graph: WebGraph,
    damping_factors: list[float] | None = None,
    tolerance: float = 1e-8,
    max_iterations: int = 100,
) -> list[DampingExperimentResult]:
    """
    Calculate PageRank for multiple damping factors.

    This allows us to investigate how the damping factor
    affects PageRank scores, convergence, and page rankings.
    """

    if damping_factors is None:
        damping_factors = [
            0.50,
            0.65,
            0.75,
            0.85,
            0.95,
        ]

    results = []

    for damping in damping_factors:

        if not 0 <= damping < 1:
            raise ValueError(
                "Damping factor must be between 0 and 1."
            )

        result = calculate_pagerank(
            graph,
            damping=damping,
            tolerance=tolerance,
            max_iterations=max_iterations,
        )

        experiment_result = DampingExperimentResult(
            damping_factor=damping,
            scores=result.scores,
            iterations=result.iterations,
            converged=result.converged,
        )

        results.append(experiment_result)

    return results


# Build a per-page table comparing ranks and scores across all tested damping factors.
def compare_damping_rankings(
    graph: WebGraph,
    experiment_results: list[DampingExperimentResult],
) -> list[dict]:
    """
    Compare the rankings of pages across damping factors.
    """

    comparisons = []

    for page_index, page in enumerate(graph.pages):

        page_comparison = {
            "page_id": page.page_id,
            "name": page.name,
            "category": page.category,
        }

        for result in experiment_results:

            scores = result.scores

            ranking_indices = np.argsort(scores)[::-1]

            ranks = np.empty(
                len(scores),
                dtype=int,
            )

            ranks[ranking_indices] = np.arange(
                1,
                len(scores) + 1,
            )

            page_comparison[
                f"rank_d{result.damping_factor}"
            ] = ranks[page_index]

            page_comparison[
                f"score_d{result.damping_factor}"
            ] = scores[page_index]

        comparisons.append(page_comparison)

    return comparisons