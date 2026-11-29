
import numpy as np
import pytest

from pagerank_explorer.dataset import load_pages, load_links
from pagerank_explorer.graph import WebGraph
from pagerank_explorer.experiments import (
    run_damping_experiment,
    compare_damping_rankings,
)


def create_test_graph():
    pages = load_pages("data/pages.csv")
    links = load_links("data/links.csv")

    return WebGraph(pages, links)


def test_experiment_returns_five_default_results():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    assert len(results) == 5


def test_experiment_uses_default_damping_factors():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    damping_factors = [
        result.damping_factor
        for result in results
    ]

    expected = [
        0.50,
        0.65,
        0.75,
        0.85,
        0.95,
    ]

    assert damping_factors == expected


def test_experiment_scores_sum_to_one():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    for result in results:
        assert np.isclose(result.scores.sum(), 1.0)


def test_experiment_scores_are_positive():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    for result in results:
        assert np.all(result.scores > 0)


def test_all_experiments_converge():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    for result in results:
        assert result.converged is True


def test_custom_damping_factors_are_supported():
    graph = create_test_graph()

    custom_factors = [0.60, 0.80, 0.90]

    results = run_damping_experiment(
        graph,
        damping_factors=custom_factors,
    )

    actual_factors = [
        result.damping_factor
        for result in results
    ]

    assert actual_factors == custom_factors


@pytest.mark.parametrize(
    "invalid_damping",
    [
        -0.1,
        1.0,
        1.5,
    ],
)
def test_invalid_damping_factors_are_rejected(
    invalid_damping,
):
    graph = create_test_graph()

    with pytest.raises(ValueError):
        run_damping_experiment(
            graph,
            damping_factors=[invalid_damping],
        )


def test_ranking_comparison_returns_all_pages():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    comparisons = compare_damping_rankings(
        graph,
        results,
    )

    assert len(comparisons) == graph.number_of_pages


def test_ranking_comparison_contains_page_information():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    comparisons = compare_damping_rankings(
        graph,
        results,
    )

    first_page = comparisons[0]

    assert "page_id" in first_page
    assert "name" in first_page
    assert "category" in first_page


def test_ranking_comparison_contains_scores_and_ranks():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    comparisons = compare_damping_rankings(
        graph,
        results,
    )

    first_page = comparisons[0]

    for damping in [0.50, 0.65, 0.75, 0.85, 0.95]:
        assert f"rank_d{damping}" in first_page
        assert f"score_d{damping}" in first_page


def test_ranks_are_between_one_and_number_of_pages():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    comparisons = compare_damping_rankings(
        graph,
        results,
    )

    for page in comparisons:
        for damping in [0.50, 0.65, 0.75, 0.85, 0.95]:
            rank = page[f"rank_d{damping}"]

            assert 1 <= rank <= graph.number_of_pages


def test_each_damping_factor_has_unique_ranks():
    graph = create_test_graph()

    results = run_damping_experiment(graph)

    comparisons = compare_damping_rankings(
        graph,
        results,
    )

    for damping in [0.50, 0.65, 0.75, 0.85, 0.95]:
        ranks = [
            page[f"rank_d{damping}"]
            for page in comparisons
        ]

        assert sorted(ranks) == list(
            range(1, graph.number_of_pages + 1)
        )
