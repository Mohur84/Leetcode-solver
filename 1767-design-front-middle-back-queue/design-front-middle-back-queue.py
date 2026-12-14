from collections import deque
class FrontMiddleBackQueue:
    def __init__(self):
        self.left = deque()
        self.right = deque()
    def pushFront(self, val: int) -> None:
        self.left.appendleft(val)
        self._balance()
    def pushMiddle(self, val: int) -> None:
        if len(self.left) > len(self.right):
            self.right.appendleft(self.left.pop())
        self.left.append(val)
    def pushBack(self, val: int) -> None:
        self.right.append(val)
        self._balance()
    def popFront(self) -> int:
        if not self.left and not self.right:
            return -1
        if self.left:
            val = self.left.popleft()
        else:
            val = self.right.popleft()
        self._balance()
        return val
    def popMiddle(self) -> int:
        if not self.left:
            return -1
        val = self.left.pop()
        self._balance()
        return val
    def popBack(self) -> int:
        if not self.right and not self.left:
            return -1
        if self.right:
            val = self.right.pop()
        else:
            val = self.left.pop()
        self._balance()
        return val
    def _balance(self):
        while len(self.left) < len(self.right):
            self.left.append(self.right.popleft())
        while len(self.left) > len(self.right) + 1:
            self.right.appendleft(self.left.pop())