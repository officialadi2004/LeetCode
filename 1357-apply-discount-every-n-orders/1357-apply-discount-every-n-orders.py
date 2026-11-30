class Cashier(object):
    __slots__ = ("n", "rem", "mult", "price")

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.rem = n
        self.mult = (100 - discount) * 0.01
        price = [0] * 201
        for p, c in zip(products, prices):
            price[p] = c
        self.price = price

    def getBill(self, product, amount):
        price = self.price
        total = 0
        for i in range(len(product)):
            total += price[product[i]] * amount[i]

        rem = self.rem - 1
        if rem == 0:
            self.rem = self.n
            return total * self.mult
        self.rem = rem
        return float(total)