class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.cnt = 1
        self.discount = 1 - 0.01 * discount
        self.ledge = {}
        for product, price in zip(products, prices):
            self.ledge[product] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        ans = 0
        for id, qty in zip(product, amount):
            ans += self.ledge[id] * qty
        if self.cnt == self.n:
            self.cnt = 1
            return ans * self.discount
        self.cnt += 1
        return ans


if __name__ == "__main__":
    cashier = Cashier(3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100])
    print(cashier.getBill([1, 2], [1, 2]))
    print(cashier.getBill([3, 7], [10, 10]))
    print(cashier.getBill([1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]))
    print(cashier.getBill([4], [10]))
    print(cashier.getBill([7, 3], [10, 10]))
    print(cashier.getBill([7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]))
    print(cashier.getBill([2, 3, 5], [5, 3, 2]))
