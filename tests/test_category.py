from src.category import Category
from src.product import Product


def test_category_initialization() -> None:
    Category.category_count = 0
    Category.product_count = 0

    product_1 = Product(
        "Samsung Galaxy S23 Ultra",
        "256GB, Grey color, 200MP camera",
        180000.0,
        5)
    product_2 = Product(
        "Iphone 15",
        "512GB, Gray color",
        210000.0,
        8)

    category = Category(
        "Smartphones",
        "Smartphones, as the category implies",
        [product_1, product_2])

    assert category.name == "Smartphones"
    assert category.description == "Smartphones, as the category implies"
    assert category.products == [product_1, product_2]


def test_category_count_and_product_count() -> None:
    Category.category_count = 0
    Category.product_count = 0

    product_1 = Product(
        "Samsung Galaxy S23 Ultra",
        "256GB, Grey color, 200MP camera",
        180000.0,
        5)
    product_2 = Product(
        "Iphone 15",
        "512GB, Gray color",
        210000.0,
        8)
    product_3 = Product(
        "Xiaomi Redmi Note 11",
        "1024GB, Синий",
        31000.0,
        14)

    Category(
        "Smartphones",
        "Smartphones, as the category implies",
        [product_1, product_2])
    Category(
        "TV",
        "Modern TV",
        [product_3])

    assert Category.category_count == 2
    assert Category.product_count == 3
