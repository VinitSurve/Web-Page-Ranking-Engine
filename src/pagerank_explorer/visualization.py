
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

from matplotlib.patches import Patch

from pagerank_explorer.graph import WebGraph
from pagerank_explorer.pagerank import PageRankResult


# Map each sorted page category to a consistent Matplotlib color.
def get_category_colors(graph: WebGraph) -> dict[str, tuple]:
    """Create a consistent color mapping for page categories."""

    categories = sorted(
        {page.category for page in graph.pages}
    )

    color_map = plt.get_cmap("tab10")

    return {
        category: color_map(index)
        for index, category in enumerate(categories)
    }


# Plot the directed CampusWeb graph with nodes colored by category and sized by PageRank.
def draw_network_graph(
    graph: WebGraph,
    page_rank_scores: np.ndarray | None = None,
    figsize: tuple[int, int] = (16, 12),
):
    """Draw a directed graph of pages and hyperlinks."""

    network_graph = nx.DiGraph()

    for page in graph.pages:
        network_graph.add_node(
            page.page_id,
            name=page.name,
            category=page.category,
        )

    for source, target in graph.links:
        network_graph.add_edge(source, target)

    positions = nx.spring_layout(
        network_graph,
        seed=42,
        k=2.0,
        iterations=250,
    )

    figure, axis = plt.subplots(figsize=figsize)

    category_colors = get_category_colors(graph)

    node_colors = [
        category_colors[page.category]
        for page in graph.pages
    ]

    if page_rank_scores is not None:
        if len(page_rank_scores) != graph.number_of_pages:
            raise ValueError(
                "PageRank scores must match the number of pages."
            )

        minimum_score = page_rank_scores.min()
        maximum_score = page_rank_scores.max()

        if maximum_score == minimum_score:
            node_sizes = np.full(
                graph.number_of_pages,
                1000,
            )
        else:
            normalized_scores = (
                (page_rank_scores - minimum_score)
                / (maximum_score - minimum_score)
            )

            node_sizes = 500 + normalized_scores * 1800

    else:
        node_sizes = 900

    nx.draw_networkx_nodes(
        network_graph,
        positions,
        node_size=node_sizes,
        node_color=node_colors,
        edgecolors="black",
        linewidths=0.8,
        alpha=0.95,
        ax=axis,
    )

    nx.draw_networkx_edges(
        network_graph,
        positions,
        edge_color="gray",
        arrows=True,
        arrowstyle="-|>",
        arrowsize=12,
        width=0.8,
        alpha=0.25,
        connectionstyle="arc3,rad=0.08",
        ax=axis,
    )

    labels = {
        page.page_id: page.name
        for page in graph.pages
    }

    nx.draw_networkx_labels(
        network_graph,
        positions,
        labels=labels,
        font_size=7,
        font_weight="bold",
        font_color="black",
        ax=axis,
    )

    legend_elements = [
        Patch(
            facecolor=category_colors[category],
            edgecolor="black",
            label=category,
        )
        for category in category_colors
    ]

    axis.legend(
        handles=legend_elements,
        title="Page Categories",
        loc="upper left",
        fontsize=9,
    )

    axis.set_title(
        "CampusWeb Directed Network Graph\n"
        "Node color = Category | Node size = PageRank",
        fontsize=16,
        fontweight="bold",
    )

    axis.axis("off")

    figure.tight_layout()

    return figure


# Plot a horizontal bar chart showing the top N pages ranked by PageRank.
def draw_pagerank_bar_chart(
    graph: WebGraph,
    page_rank_scores: np.ndarray,
    top_n: int = 10,
    figsize: tuple[int, int] = (12, 8),
):
    """Draw a horizontal bar chart of the top PageRank pages."""

    if len(page_rank_scores) != graph.number_of_pages:
        raise ValueError(
            "PageRank scores must match the number of pages."
        )

    if top_n <= 0:
        raise ValueError("top_n must be greater than zero.")

    top_n = min(top_n, graph.number_of_pages)

    page_results = []

    for index, page in enumerate(graph.pages):
        page_results.append(
            {
                "name": page.name,
                "category": page.category,
                "score": page_rank_scores[index],
            }
        )

    page_results.sort(
        key=lambda item: item["score"],
        reverse=True,
    )

    top_pages = page_results[:top_n]

    top_pages.reverse()

    names = [
        page["name"]
        for page in top_pages
    ]

    scores = [
        page["score"]
        for page in top_pages
    ]

    category_colors = get_category_colors(graph)

    colors = [
        category_colors[page["category"]]
        for page in top_pages
    ]

    figure, axis = plt.subplots(figsize=figsize)

    bars = axis.barh(
        names,
        scores,
        color=colors,
        edgecolor="black",
        linewidth=0.5,
    )

    for bar, score in zip(bars, scores):
        axis.text(
            bar.get_width() + 0.001,
            bar.get_y() + bar.get_height() / 2,
            f"{score:.5f}",
            va="center",
            fontsize=9,
        )

    legend_elements = [
        Patch(
            facecolor=category_colors[category],
            edgecolor="black",
            label=category,
        )
        for category in category_colors
    ]

    axis.legend(
        handles=legend_elements,
        title="Category",
        loc="lower right",
    )

    axis.set_title(
        f"Top {top_n} Pages by PageRank",
        fontsize=16,
        fontweight="bold",
    )

    axis.set_xlabel("PageRank Score")
    axis.set_ylabel("Page")

    axis.grid(
        axis="x",
        linestyle="--",
        alpha=0.4,
    )

    axis.set_axisbelow(True)

    figure.tight_layout()

    return figure


# Plot the L1 difference per iteration on a log scale to show convergence.
def draw_convergence_plot(
    result: PageRankResult,
    tolerance: float = 1e-8,
    figsize: tuple[int, int] = (10, 6),
):
    """Visualize Power Iteration convergence."""

    if not result.convergence_history:
        raise ValueError(
            "Convergence history is empty."
        )

    iterations = range(
        1,
        len(result.convergence_history) + 1,
    )

    differences = result.convergence_history

    figure, axis = plt.subplots(figsize=figsize)

    axis.semilogy(
        iterations,
        differences,
        marker="o",
        markersize=4,
        linewidth=2,
        label="L1 Difference",
    )

    axis.axhline(
        y=tolerance,
        color="red",
        linestyle="--",
        linewidth=1.5,
        label=f"Tolerance = {tolerance:.0e}",
    )

    axis.scatter(
        result.iterations,
        differences[-1],
        color="green",
        s=100,
        zorder=5,
        label="Final Iteration",
    )

    axis.annotate(
        f"Iteration {result.iterations}\n"
        f"Difference = {differences[-1]:.2e}",
        xy=(
            result.iterations,
            differences[-1],
        ),
        xytext=(
            result.iterations - 8,
            differences[-1] * 5,
        ),
        arrowprops={
            "arrowstyle": "->",
            "color": "green",
        },
        fontsize=9,
    )

    axis.set_title(
        "PageRank Power Iteration Convergence",
        fontsize=15,
        fontweight="bold",
    )

    axis.set_xlabel("Iteration")
    axis.set_ylabel("L1 Difference Between Rank Vectors")

    axis.grid(
        True,
        which="both",
        linestyle="--",
        alpha=0.4,
    )

    axis.legend()

    figure.tight_layout()

    return figure


# Plot a histogram of all PageRank scores with mean and median markers.
def draw_score_distribution(
    page_rank_scores: np.ndarray,
    figsize: tuple[int, int] = (10, 6),
):
    """Draw a histogram of PageRank score distribution."""

    if len(page_rank_scores) == 0:
        raise ValueError(
            "PageRank scores cannot be empty."
        )

    mean_score = np.mean(page_rank_scores)
    median_score = np.median(page_rank_scores)

    figure, axis = plt.subplots(figsize=figsize)

    axis.hist(
        page_rank_scores,
        bins=10,
        edgecolor="black",
        alpha=0.75,
    )

    axis.axvline(
        mean_score,
        linestyle="--",
        linewidth=2,
        label=f"Mean = {mean_score:.5f}",
    )

    axis.axvline(
        median_score,
        linestyle=":",
        linewidth=2,
        label=f"Median = {median_score:.5f}",
    )

    axis.set_title(
        "Distribution of PageRank Scores",
        fontsize=15,
        fontweight="bold",
    )

    axis.set_xlabel("PageRank Score")
    axis.set_ylabel("Number of Pages")

    axis.grid(
        axis="y",
        linestyle="--",
        alpha=0.4,
    )

    axis.set_axisbelow(True)

    axis.legend()

    figure.tight_layout()

    return figure
