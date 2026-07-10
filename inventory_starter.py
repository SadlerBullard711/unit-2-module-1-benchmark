"""
Inventory System - Starter Code
Fill in the TODOs to complete the dataclasses benchmark.
"""

from dataclasses import dataclass, field
from typing import List

@dataclass
class Product:
    name: str
    price: float
    quantity: int
    tags: List[str] = field(default_factory=list)
    quantity = 0

    def total_value(self):
        return self.price * self.quantity


@dataclass
class Inventory:
    products: List[Product] = field(default_factory=list)

    def add_product(self, product):
        self.products.append(product)
        return

    def total_inventory_value(self):
        sum = 0
        for product in self.products:
            sum += product.price
        return sum

    def low_stock(self, threshold=5):
        low_stock_list = []
        for product in self.products:
            if product.quantity < threshold:
                low_stock_list.append(product.name)
        return low_stock_list


if __name__ == "__main__":
    # 1. Create an Inventory
    test_inventory = Inventory()
    # 2. Add at least 3 Products (vary quantities, at least one < 5)
    product_1, product_2, product_3 = Product(name="Beans", price=1.0, quantity=3), Product(name="Banana",price=10.0, quantity=8), Product(name="Rice", price=5.0, quantity=20)
    test_inventory.add_product(product_1)
    test_inventory.add_product(product_2)
    test_inventory.add_product(product_3)
    # 3. Print total inventory value, formatted to 2 decimal places
    total = 0.00
    for product in test_inventory.products:
        total += product.quantity * product.price
    print(total)
    # 4. Print low-stock product names
    for product in test_inventory.low_stock():
        print(product)
    # 5. Print one Product directly to show the auto-generated __repr__
    print(product_1)
    pass
