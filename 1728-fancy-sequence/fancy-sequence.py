class Fancy:
    MOD = 10**9 + 7
    def __init__(self):
        self.values = []
        self.mul = 1
        self.add = 0
    def append(self, val: int) -> None:
        self.values.append((val - self.add) * pow(self.mul, self.MOD - 2, self.MOD) % self.MOD)
    def addAll(self, inc: int) -> None:
        self.add = (self.add + inc) % self.MOD
    def multAll(self, m: int) -> None:
        self.mul = self.mul * m % self.MOD
        self.add = self.add * m % self.MOD
    def getIndex(self, idx: int) -> int:
        if idx >= len(self.values):
            return -1
        return (self.values[idx] * self.mul + self.add) % self.MOD