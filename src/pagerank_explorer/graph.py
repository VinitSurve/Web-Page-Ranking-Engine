from pagerank_explorer.models import Page


class WebGraph:
    def __init__(self, pages: list[Page], links: list[tuple[str, str]]):
        self.pages = pages
        self.links = links

        self.page_ids = [page.page_id for page in pages]

        self._validate_links()

    def _validate_links(self):
        valid_page_ids = set(self.page_ids)

        for source, target in self.links:
            if source not in valid_page_ids:
                raise ValueError(f"Unknown source page: {source}")

            if target not in valid_page_ids:
                raise ValueError(f"Unknown target page: {target}")

    @property
    def number_of_pages(self) -> int:
        return len(self.pages)

    @property
    def number_of_links(self) -> int:
        return len(self.links)