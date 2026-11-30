from dataclasses import dataclass


@dataclass
class Page:
    page_id: str
    name: str
    category: str
    url: str = ""

    # Validate that page ID, name, and category are not blank.
    def __post_init__(self):
        if not self.page_id.strip():
            raise ValueError("Page ID cannot be empty.")

        if not self.name.strip():
            raise ValueError("Page name cannot be empty.")

        if not self.category.strip():
            raise ValueError("Page category cannot be empty.")