from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.factor = (100 - discount) / 100
        self.count = 0
        # IDs are in [1, 200], so a flat array beats a dict
        self.price = [0] * 201
        for p, c in zip(products, prices):
            self.price[p] = c

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count += 1
        price = self.price
        bill = 0
        for p, a in zip(product, amount):
            bill += price[p] * a          # stays an exact integer
        if self.count % self.n == 0:
            return bill * self.factor
        return float(bill)