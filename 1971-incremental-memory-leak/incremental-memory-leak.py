class Solution:
    def memLeak(self, memory1: int, memory2: int) -> List[int]:
        i = 1
        while True:
            if memory1 >= memory2:
                memory1 -= i
            else:
                memory2 -= i
            if memory1 < 0 or memory2 < 0:
                return [i, memory1 + i if memory1 < 0 else memory1,
                        memory2 + i if memory2 < 0 else memory2]
            i += 1