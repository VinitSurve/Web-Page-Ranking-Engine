
import streamlit as st
import pandas as pd

from pagerank_explorer.dataset import load_pages, load_links
from pagerank_explorer.graph import WebGraph
from pagerank_explorer.pagerank import calculate_pagerank


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PageRank Explorer",
    page_icon="🔗",
    layout="wide",
)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

# Load and cache CampusWeb pages and links from the CSV files.
@st.cache_data
def load_dataset():
    pages = load_pages("data/pages.csv")
    links = load_links("data/links.csv")

    return pages, links


pages, links = load_dataset()

graph = WebGraph(pages, links)


# --------------------------------------------------
# CALCULATE PAGERANK
# --------------------------------------------------

# Run and cache PageRank calculation on the graph with default settings.
@st.cache_data
def calculate_default_pagerank(_graph):
    return calculate_pagerank(_graph)


pagerank_result = calculate_default_pagerank(graph)

scores = pagerank_result.scores


# --------------------------------------------------
# CREATE RANKING DATA
# --------------------------------------------------

page_names = {
    page.page_id: page.name
    for page in pages
}

ranking_data = []

for index, page in enumerate(pages):

    incoming_links = [
        source
        for source, target in links
        if target == page.page_id
    ]

    outgoing_links = [
        target
        for source, target in links
        if source == page.page_id
    ]

    ranking_data.append(
        {
            "Page ID": page.page_id,
            "Page": page.name,
            "Category": page.category,
            "PageRank Score": scores[index],
            "Incoming Links": len(incoming_links),
            "Outgoing Links": len(outgoing_links),
        }
    )


ranking_data = sorted(
    ranking_data,
    key=lambda item: item["PageRank Score"],
    reverse=True,
)

for rank, page_data in enumerate(ranking_data, start=1):
    page_data["Rank"] = rank


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("PageRank Explorer")

st.markdown(
    """
    An interactive exploration of the PageRank algorithm.

    Analyze a directed web graph, understand page importance,
    compare mathematical methods, and experiment with damping factors.
    """
)

st.divider()


# --------------------------------------------------
# OVERVIEW METRICS
# --------------------------------------------------

st.subheader("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Pages",
        value=graph.number_of_pages,
    )

with col2:
    st.metric(
        label="Total Links",
        value=graph.number_of_links,
    )

with col3:
    st.metric(
        label="Average PageRank",
        value=f"{scores.mean():.5f}",
    )

with col4:
    st.metric(
        label="Iterations",
        value=pagerank_result.iterations,
    )


# --------------------------------------------------
# ALGORITHM STATUS
# --------------------------------------------------

st.subheader("Algorithm Status")

status_col1, status_col2, status_col3 = st.columns(3)

with status_col1:
    st.write("**Convergence**")

    if pagerank_result.converged:
        st.success("Converged successfully")
    else:
        st.warning("Did not converge")

with status_col2:
    st.write("**Damping Factor**")
    st.info("0.85")

with status_col3:
    st.write("**Total PageRank Score**")
    st.info(f"{scores.sum():.6f}")


st.divider()


# --------------------------------------------------
# CATEGORY FILTER
# --------------------------------------------------

st.header("PageRank Rankings")

st.markdown(
    "Filter the rankings by page category."
)

all_categories = sorted(
    set(page.category for page in pages)
)

selected_categories = st.multiselect(
    "Select categories",
    options=all_categories,
    default=all_categories,
)


filtered_ranking_data = [
    item
    for item in ranking_data
    if item["Category"] in selected_categories
]


# --------------------------------------------------
# TOP 10 VISUALIZATION
# --------------------------------------------------

st.subheader("Top 10 Pages")

if filtered_ranking_data:

    top_10_pages = filtered_ranking_data[:10]

    chart_data = pd.DataFrame(top_10_pages)

    chart_data = chart_data.set_index("Page")

    st.bar_chart(
        chart_data["PageRank Score"],
        horizontal=True,
    )

else:

    st.info("Select at least one category to display the chart.")


# --------------------------------------------------
# RANKING TABLE
# --------------------------------------------------

st.subheader("Ranking Table")

if filtered_ranking_data:

    ranking_table = [
        {
            "Rank": item["Rank"],
            "Page": item["Page"],
            "Category": item["Category"],
            "PageRank Score": item["PageRank Score"],
            "Incoming Links": item["Incoming Links"],
            "Outgoing Links": item["Outgoing Links"],
        }
        for item in filtered_ranking_data
    ]

    st.dataframe(
        ranking_table,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Rank": st.column_config.NumberColumn(
                "Rank",
                format="%d",
            ),
            "PageRank Score": st.column_config.NumberColumn(
                "PageRank Score",
                format="%.8f",
            ),
        },
    )

else:

    st.warning("No pages match the selected categories.")


# --------------------------------------------------
# SELECT A PAGE
# --------------------------------------------------

st.subheader("Explore an Individual Page")

if filtered_ranking_data:

    selected_page_name = st.selectbox(
        "Select a page",
        options=[
            item["Page"]
            for item in filtered_ranking_data
        ],
    )

    selected_page = next(
        item
        for item in filtered_ranking_data
        if item["Page"] == selected_page_name
    )


    # --------------------------------------------------
    # PAGE DETAILS
    # --------------------------------------------------

    detail_col1, detail_col2, detail_col3, detail_col4 = st.columns(4)

    with detail_col1:
        st.metric(
            "PageRank",
            f"{selected_page['PageRank Score']:.8f}",
        )

    with detail_col2:
        st.metric(
            "Rank",
            f"{selected_page['Rank']} / {graph.number_of_pages}",
        )

    with detail_col3:
        st.metric(
            "Incoming Links",
            selected_page["Incoming Links"],
        )

    with detail_col4:
        st.metric(
            "Outgoing Links",
            selected_page["Outgoing Links"],
        )


    st.write(
        f"**Category:** {selected_page['Category']}"
    )

    selected_page_id = selected_page["Page ID"]


    incoming_page_ids = [
        source
        for source, target in links
        if target == selected_page_id
    ]

    outgoing_page_ids = [
        target
        for source, target in links
        if source == selected_page_id
    ]


    incoming_page_names = [
        page_names[page_id]
        for page_id in incoming_page_ids
    ]

    outgoing_page_names = [
        page_names[page_id]
        for page_id in outgoing_page_ids
    ]


    connection_col1, connection_col2 = st.columns(2)

    with connection_col1:

        st.markdown("**Pages linking to this page**")

        if incoming_page_names:
            for name in incoming_page_names:
                st.write(f"← {name}")
        else:
            st.write("No incoming links.")

    with connection_col2:

        st.markdown("**Pages this page links to**")

        if outgoing_page_names:
            for name in outgoing_page_names:
                st.write(f"→ {name}")
        else:
            st.write("No outgoing links.")

else:

    st.info("Select categories to explore individual pages.")


st.divider()


# --------------------------------------------------
# DATASET INFORMATION
# --------------------------------------------------

st.subheader("About CampusWeb")

st.markdown(
    """
    CampusWeb is a synthetic directed network created for this project.

    It contains educational and technology-related pages connected
    through simulated hyperlinks.

    **Dataset characteristics:**
    - 25 pages
    - 111 directed links
    - 4 page categories
    - Synthetic data for mathematical experimentation
    """
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.caption(
    "PageRank Explorer | Mathematical Foundations with Python"
)
