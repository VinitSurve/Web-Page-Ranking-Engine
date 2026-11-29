import numpy as np

from pagerank_explorer.dataset import load_pages, load_links
from pagerank_explorer.graph import WebGraph
from pagerank_explorer.eigenvector import calculate_pagerank_eigenvector
from pagerank_explorer.pagerank import calculate_pagerank


def create_test_graph():
    pages = load_pages("data/pages.csv")
    links = load_links("data/links.csv")

    return WebGraph(pages, links)


def test_eigenvector_pagerank_scores_sum_to_one():
    graph = create_test_graph()

    scores = calculate_pagerank_eigenvector(graph)

    assert np.isclose(scores.sum(), 1.0)


def test_eigenvector_pagerank_scores_are_positive():
    graph = create_test_graph()

    scores = calculate_pagerank_eigenvector(graph)

    assert np.all(scores > 0)


def test_eigenvector_method_matches_power_iteration():
    graph = create_test_graph()

    power_result = calculate_pagerank(graph)

    eigenvector_scores = calculate_pagerank_eigenvector(graph)

    assert np.allclose(
        power_result.scores,
        eigenvector_scores,
        atol=1e-8,
    )