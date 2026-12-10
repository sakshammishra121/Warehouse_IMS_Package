from abc import ABC, abstractmethod
import os

class Location:
    def __init__(self, aisle, shelf):
        if not aisle or not shelf:
            raise ValueError("Aisle and shelf cannot be empty.")
        self.aisle = str(aisle)
        self.shelf = str(shelf)

    def get_code(self):
        return f"Zone-{self.aisle}-Rack{self.shelf}"


class BaseProduct(ABC):
    def __init__(self, sku, name, price):
        if not sku or not name or price < 0:
            raise ValueError("Invalid product details or negative price.")
        self.sku = str(sku)
        self.name = str(name)
        self.price = float(price)

    @abstractmethod
    def calculate_tax(self):
        pass


class StockItem(BaseProduct):
    def __init__(self, sku, name, price, qty, aisle, shelf):
        super().__init__(sku, name, price)
        self._qty = max(0, int(qty))
        self.location = Location(aisle, shelf)

    @property
    def qty(self):
        return self._qty

    def restock(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        self._qty += amount
        return self._qty

    def calculate_tax(self):
        return self.price * 0.18


if __name__ == "__main__":
    api_key = os.getenv("WAREHOUSE_API_KEY", "")
    item = StockItem("SKU-99", "Router", 4500.0, 10, "A", "4")
    print(
        f"Product: {item.name} | Location: {item.location.get_code()} | "
        f"Qty: {item.qty} | Tax: Rs. {item.calculate_tax():.2f} | "
        f"Key Loaded: {bool(api_key)}"
    )