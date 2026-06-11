class ItemNotFoundError(Exception):
    def __init__(self, drink_code):
        self.drink_code = drink_code
        super().__init__(f"ItemNotFoundError - Code: {drink_code}")


class InvalidQuantityError(Exception):
    def __init__(self, quantity):
        self.quantity = quantity
        super().__init__(f"InvalidQuantityError - Quantity: {quantity}")