import numpy as np

from pagerank_explorer.graph import WebGraph
from pagerank_explorer.matrix import create_transition_matrix


# Compute exact PageRank by solving the linear system (I - d*P) * r = (1 - d) / N.
def calculate_pagerank_linear_system(
    graph: WebGraph,
    damping: float = 0.85,
) -> np.ndarray:

    number_of_pages = graph.number_of_pages

    transition_matrix = create_transition_matrix(graph)

    identity_matrix = np.eye(number_of_pages)

    coefficient_matrix = (
        identity_matrix - damping * transition_matrix
    )

    right_hand_side = np.ones(number_of_pages) * (
        (1 - damping) / number_of_pages
    )

    rank_vector = np.linalg.solve(
        coefficient_matrix,
        right_hand_side,
    )

    return rank_vector