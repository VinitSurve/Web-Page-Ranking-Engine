import numpy as np

from pagerank_explorer.dataset import load_pages, load_links
from pagerank_explorer.graph import WebGraph
from pagerank_explorer.matrix import create_google_matrix
from pagerank_explorer.pagerank import calculate_pagerank


def create_test_graph():
    pages = load_pages("data/pages.csv")
    links = load_links("data/links.csv")

    return WebGraph(pages, links)


def test_pagerank_returns_correct_number_of_scores():
    graph = create_test_graph()

    result = calculate_pagerank(graph)

    assert len(result.scores) == graph.number_of_pages


def test_pagerank_scores_are_positive():
    graph = create_test_graph()

    result = calculate_pagerank(graph)

    assert np.all(result.scores > 0)


def test_pagerank_scores_sum_to_one():
    graph = create_test_graph()

    result = calculate_pagerank(graph)

    assert np.isclose(result.scores.sum(), 1.0)


def test_pagerank_satisfies_fixed_point_equation():
    graph = create_test_graph()

    result = calculate_pagerank(graph)
    google_matrix = create_google_matrix(graph)

    expected_scores = google_matrix @ result.scores

    assert np.allclose(result.scores, expected_scores, atol=1e-8)


def test_pagerank_reports_convergence():
    graph = create_test_graph()

    result = calculate_pagerank(graph)

    assert result.converged is True


def test_pagerank_reports_iterations():
    graph = create_test_graph()

    result = calculate_pagerank(graph)

    assert 1 <= result.iterations <= 100


def test_convergence_history_matches_iterations():
    graph = create_test_graph()

    result = calculate_pagerank(graph)

    assert len(result.convergence_history) == result.iterations