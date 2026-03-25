import json

from src.category import Category
from src.product import Product
from src.utils import load_data_from_json


def test_load_data_from_json(tmp_path) -> None:
    Category.category_count = 0
    Category.product_count = 0

    data = [
        {
            "name": "Смартфоны",
            "description": (
                "Смартфоны, как средство не только коммуникации, "
                "но и получение дополнительных функций для удобства жизни"
            ),
            "products": [
                {
                    "name": "Samsung Galaxy C23 Ultra",
                    "description": "256GB, Серый цвет, 200MP камера",
                    "price": 180000.0,
                    "quantity": 5,
                },
                {
                    "name": "Iphone 15",
                    "description": "512GB, Gray space",
                    "price": 210000.0,
                    "quantity": 8,
                },
            ],
        },
        {
            "name": "Телевизоры",
            "description": (
                "Современный телевизор,"
                " который позволяет наслаждаться просмотром, "
                "станет вашим другом и помощником"
            ),
            "products": [
                {
                    "name": '55" QLED 4K',
                    "description": "Фоновая подсветка",
                    "price": 123000.0,
                    "quantity": 7,
                }
            ],
        },
    ]

    json_file = tmp_path / "products.json"
    json_file.write_text(json.dumps(
        data, ensure_ascii=False),
        encoding="utf-8")

    categories = load_data_from_json(str(json_file))

    assert len(categories) == 2
    assert isinstance(categories[0], Category)
    assert isinstance(categories[1], Category)

    assert categories[0].name == "Смартфоны"
    assert categories[0].description == (
        "Смартфоны, как средство не только коммуникации, "
        "но и получение дополнительных функций для удобства жизни"
    )
    assert len(categories[0].products) == 2
    assert isinstance(categories[0].products[0], Product)

    assert categories[1].name == "Телевизоры"
    assert len(categories[1].products) == 1
    assert isinstance(categories[1].products[0], Product)

    assert Category.category_count == 2
    assert Category.product_count == 3
