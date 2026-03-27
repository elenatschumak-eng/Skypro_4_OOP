from src.product import Product


class Category:
    """Class for storing category information."""

    name: str
    description: str
    products: list[Product]

    category_count: int = 0
    product_count: int = 0

    def __init__(
            self,
            name: str,
            description: str,
            products: list[Product]
    ) -> None:
        """Initialize a category object."""
        self.name = name
        self.description = description
        self.products = products

        Category.category_count += 1
        Category.product_count += len(products)
