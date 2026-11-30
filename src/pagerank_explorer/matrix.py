import numpy as np

from pagerank_explorer.graph import WebGraph


# Build the N x N binary adjacency matrix (rows = source, columns = target).
def create_adjacency_matrix(graph: WebGraph) -> np.ndarray:
    number_of_pages = graph.number_of_pages

    matrix = np.zeros((number_of_pages, number_of_pages), dtype=int)

    page_index = {
        page_id: index
        for index, page_id in enumerate(graph.page_ids)
    }

    for source, target in graph.links:
        source_index = page_index[source]
        target_index = page_index[target]

        matrix[source_index, target_index] = 1

    return matrix

# Build the column-stochastic transition matrix, replacing dangling columns with 1/N.
def create_transition_matrix(graph: WebGraph) -> np.ndarray:
    number_of_pages = graph.number_of_pages

    matrix = np.zeros(
        (number_of_pages, number_of_pages),
        dtype=float,
    )

    page_index = {
        page_id: index
        for index, page_id in enumerate(graph.page_ids)
    }

    out_degree = np.zeros(number_of_pages, dtype=int)

    for source, target in graph.links:
        source_index = page_index[source]
        out_degree[source_index] += 1

    for source, target in graph.links:
        source_index = page_index[source]
        target_index = page_index[target]

        probability = 1 / out_degree[source_index]

        matrix[target_index, source_index] = probability

    # Handle dangling nodes
    dangling_nodes = out_degree == 0

    matrix[:, dangling_nodes] = 1 / number_of_pages

    return matrix

# Combine the transition matrix and uniform teleportation into the Google Matrix.
def create_google_matrix(
    graph: WebGraph,
    damping: float = 0.85,
) -> np.ndarray:
    number_of_pages = graph.number_of_pages

    transition_matrix = create_transition_matrix(graph)

    dangling_nodes = transition_matrix.sum(axis=0) == 0

    transition_matrix[:, dangling_nodes] = 1 / number_of_pages

    teleportation_matrix = np.ones(
        (number_of_pages, number_of_pages)
    ) / number_of_pages

    google_matrix = (
        damping * transition_matrix
        + (1 - damping) * teleportation_matrix
    )

    return google_matrix