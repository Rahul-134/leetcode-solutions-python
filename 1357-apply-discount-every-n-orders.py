class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        total = 0
        self.count += 1
        for i, j in enumerate(product):
            p_index = self.products.index(j)
            total += amount[i] * self.prices[p_index]
        if self.count % self.n == 0:
            return total * ((100 - self.discount) / 100)
        return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)

operations = ["Cashier","getBill","getBill","getBill","getBill","getBill","getBill","getBill"]
values = [[3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100]],[[1,2],[1,2]],[[3,7],[10,10]],[[1,2,3,4,5,6,7],[1,1,1,1,1,1,1]],[[4],[10]],[[7,3],[10,10]],[[7,5,3,1,6,4,2],[10,10,10,9,9,9,7]],[[2,3,5],[5,3,2]]]

result = []
cashier = None

for operation, value in zip(operations, values):
    if operation == "Cashier":
        cashier = Cashier(*value)
        result.append(None)
    else:
        result.append(cashier.getBill(*value))

print(result)