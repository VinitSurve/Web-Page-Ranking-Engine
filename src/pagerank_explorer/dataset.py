import csv
from pathlib import Path

from pagerank_explorer.models import Page


def load_pages(file_path: str | Path) -> list[Page]:
    pages = []

    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            page = Page(
                page_id=row["page_id"],
                name=row["name"],
                category=row["category"],
                url=row["url"],
            )

            pages.append(page)

    return pages

def load_links(file_path: str | Path) -> list[tuple[str, str]]:
    links = []

    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            source = row["source"]
            target = row["target"]

            links.append((source, target))

    return links