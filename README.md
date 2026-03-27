## Implemented functionality

In this homework, the `Product` and `Category` classes were implemented.

### Product
The `Product` class stores:
- product name
- description
- price
- quantity in stock

### Category
The `Category` class stores:
- category name
- description
- list of products

The `Category` class also has two class attributes:
- `category_count` — total number of created categories
- `product_count` — total number of products in all categories
### JSON loading
A utility function `load_data_from_json` was added.

It reads data from a JSON file and creates:
- `Category` objects
- `Product` objects inside each category

The function returns a list of created categories.