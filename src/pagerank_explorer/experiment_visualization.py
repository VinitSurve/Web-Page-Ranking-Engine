
import matplotlib.pyplot as plt
import numpy as np

from pagerank_explorer.graph import WebGraph
from pagerank_explorer.experiments import DampingExperimentResult


# Plot how the top N pages' PageRank scores change across damping factors.
def draw_damping_score_comparison(
    graph: WebGraph,
    experiment_results: list[DampingExperimentResult],
    top_n: int = 5,
    figsize: tuple[int, int] = (12, 7),
):
    """
    Show how the PageRank scores of the top pages
    change across different damping factors.
    """

    if not experiment_results:
        raise ValueError(
            "Experiment results cannot be empty."
        )

    reference_result = min(
        experiment_results,
        key=lambda result: abs(result.damping_factor - 0.85),
    )

    ranking_indices = np.argsort(
        reference_result.scores
    )[::-1]

    top_n = min(top_n, graph.number_of_pages)

    selected_indices = ranking_indices[:top_n]

    selected_pages = [
        graph.pages[index]
        for index in selected_indices
    ]

    figure, axis = plt.subplots(figsize=figsize)

    colors = plt.get_cmap("tab10")

    damping_values = [
        result.damping_factor
        for result in experiment_results
    ]

    for line_index, (page_index, page) in enumerate(
        zip(selected_indices, selected_pages)
    ):

        scores = [
            result.scores[page_index]
            for result in experiment_results
        ]

        axis.plot(
            damping_values,
            scores,
            marker="o",
            linewidth=2,
            markersize=6,
            label=page.name,
            color=colors(line_index),
        )

    axis.set_title(
        "PageRank Scores vs. Damping Factor",
        fontsize=15,
        fontweight="bold",
    )

    axis.set_xlabel("Damping Factor")
    axis.set_ylabel("PageRank Score")

    axis.grid(
        True,
        linestyle="--",
        alpha=0.4,
    )

    axis.legend(
        title="Pages",
        bbox_to_anchor=(1.02, 1),
        loc="upper left",
    )

    figure.tight_layout()

    return figure


# Plot a bar chart of iterations needed to converge for each damping factor.
def draw_damping_iterations_chart(
    experiment_results: list[DampingExperimentResult],
    figsize: tuple[int, int] = (10, 6),
):
    """
    Show how the damping factor affects the number
    of iterations required for convergence.
    """

    if not experiment_results:
        raise ValueError(
            "Experiment results cannot be empty."
        )

    damping_values = [
        result.damping_factor
        for result in experiment_results
    ]

    iterations = [
        result.iterations
        for result in experiment_results
    ]

    figure, axis = plt.subplots(figsize=figsize)

    bars = axis.bar(
        damping_values,
        iterations,
        width=0.08,
        edgecolor="black",
        alpha=0.8,
    )

    for bar, iteration_count in zip(
        bars,
        iterations,
    ):
        axis.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            str(iteration_count),
            ha="center",
            va="bottom",
            fontsize=10,
        )

    axis.set_title(
        "Convergence Iterations vs. Damping Factor",
        fontsize=15,
        fontweight="bold",
    )

    axis.set_xlabel("Damping Factor")
    axis.set_ylabel("Number of Iterations")

    axis.set_xticks(damping_values)

    axis.grid(
        axis="y",
        linestyle="--",
        alpha=0.4,
    )

    axis.set_axisbelow(True)

    figure.tight_layout()

    return figure
