import numpy as np

from pagerank_explorer.graph import WebGraph
from pagerank_explorer.matrix import create_google_matrix


# Compute PageRank by finding and normalizing the Google Matrix eigenvector for eigenvalue 1.
def calculate_pagerank_eigenvector(
    graph: WebGraph,
    damping: float = 0.85,
) -> np.ndarray:

    google_matrix = create_google_matrix(graph, damping)

    eigenvalues, eigenvectors = np.linalg.eig(google_matrix)

    dominant_index = np.argmin(np.abs(eigenvalues - 1))

    rank_vector = np.real(eigenvectors[:, dominant_index])

    rank_vector = np.abs(rank_vector)

    rank_vector = rank_vector / rank_vector.sum()

    return rank_vector