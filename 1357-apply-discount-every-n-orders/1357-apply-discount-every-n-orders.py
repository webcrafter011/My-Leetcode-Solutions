class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.cnt = 0
        self.prices = {}
        self.discount = discount
        self.n = n

        for i, pd in enumerate(products):
            self.prices[products[i]] = prices[i]


    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.cnt += 1
        give_discount = False 

        if self.cnt % self.n == 0:
            give_discount = True

        total = 0

        for i, pd in enumerate(product):
            total += self.prices[pd] * amount[i]
        
        if give_discount:
            return total * ((100 - self.discount) / 100)
        
        return total
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)