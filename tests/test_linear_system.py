import numpy as np

from pagerank_explorer.dataset import load_pages, load_links
from pagerank_explorer.graph import WebGraph
from pagerank_explorer.linear_system import calculate_pagerank_linear_system

def create_test_graph():
    pages = load_pages("data/pages.csv")
    links = load_links("data/links.csv")

    return WebGraph(pages, links)

def test_linear_system_returns_correct_number_of_scores():
    graph = create_test_graph()

    scores = calculate_pagerank_linear_system(graph)

    assert len(scores) == graph.number_of_pages

def test_linear_system_scores_are_positive():
    graph = create_test_graph()

    scores = calculate_pagerank_linear_system(graph)

    assert np.all(scores > 0)

def test_linear_system_scores_sum_to_one():
    graph = create_test_graph()

    scores = calculate_pagerank_linear_system(graph)

    assert np.isclose(scores.sum(), 1.0)

def test_linear_system_satisfies_page_rank_equation():
    graph = create_test_graph()

    scores = calculate_pagerank_linear_system(graph)

    from pagerank_explorer.matrix import create_transition_matrix

    transition_matrix = create_transition_matrix(graph)

    damping = 0.85
    number_of_pages = graph.number_of_pages

    identity_matrix = np.eye(number_of_pages)

    coefficient_matrix = identity_matrix - (
        damping * transition_matrix
    )

    right_hand_side = np.ones(number_of_pages) * (
        (1 - damping) / number_of_pages
    )

    assert np.allclose(
        coefficient_matrix @ scores,
        right_hand_side,
        atol=1e-8,
    )

def test_linear_system_matches_power_iteration():
    graph = create_test_graph()

    linear_scores = calculate_pagerank_linear_system(graph)

    from pagerank_explorer.pagerank import calculate_pagerank

    power_scores = calculate_pagerank(graph).scores

    assert np.allclose(
        linear_scores,
        power_scores,
        atol=1e-8,
    )

