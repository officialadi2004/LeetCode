class ProductOfNumbers(object):
    __slots__ = ("pref",)

    def __init__(self):
        self.pref = [1]

    def add(self, num):
        if num == 0:
            self.pref = [1]
        else:
            pref = self.pref
            pref.append(pref[-1] * num)

    def getProduct(self, k):
        pref = self.pref
        if k >= len(pref):
            return 0
        return pref[-1] // pref[-1 - k]