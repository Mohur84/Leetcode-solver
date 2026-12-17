class MKAverage:
    def __init__(self, m: int, k: int):
        self.m=m
        self.k=k
        self.window=deque()
        self.values=SortedList()
    def addElement(self, num: int) -> None:
        self.window.append(num)
        self.values.add(num)
        if len(self.window)>self.m:
            old=self.window.popleft()
            self.values.remove(old)
    def calculateMKAverage(self) -> int:
        if len(self.window)<self.m:
            return -1
        return sum(self.values[self.k:self.m-self.k])//(self.m-2*self.k)