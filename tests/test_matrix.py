import numpy as np

from pagerank_explorer.models import Page
from pagerank_explorer.graph import WebGraph
from pagerank_explorer.matrix import create_transition_matrix, create_google_matrix


def create_dangling_test_graph():
    pages = [
        Page("A", "Page A", "Test"),
        Page("B", "Page B", "Test"),
        Page("C", "Page C", "Test"),
    ]

    links = [
        ("A", "B"),
        ("B", "C"),
    ]

    return WebGraph(pages, links)


def test_dangling_node_transition_column_is_uniform():
    graph = create_dangling_test_graph()

    transition_matrix = create_transition_matrix(graph)

    dangling_column = transition_matrix[:, 2]

    expected = np.ones(3) / 3

    assert np.allclose(dangling_column, expected)


def test_transition_matrix_columns_sum_to_one_with_dangling_nodes():
    graph = create_dangling_test_graph()

    transition_matrix = create_transition_matrix(graph)

    column_sums = transition_matrix.sum(axis=0)

    assert np.allclose(column_sums, 1.0)


def test_google_matrix_columns_sum_to_one_with_dangling_nodes():
    graph = create_dangling_test_graph()

    google_matrix = create_google_matrix(graph)

    column_sums = google_matrix.sum(axis=0)

    assert np.allclose(column_sums, 1.0)


def test_pagerank_works_with_dangling_nodes():
    graph = create_dangling_test_graph()

    from pagerank_explorer.pagerank import calculate_pagerank

    result = calculate_pagerank(graph)

    assert result.converged
    assert np.isclose(result.scores.sum(), 1.0)
    assert np.all(result.scores > 0)