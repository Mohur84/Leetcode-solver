class Solution:
    def rotateTheBox(self, box: List[List[str]]) -> List[List[str]]:
        m, n = len(box), len(box[0])
        for i in range(m):
            write = n - 1
            for j in range(n - 1, -1, -1):
                if box[i][j] == '*':
                    write = j - 1
                elif box[i][j] == '#':
                    box[i][j] = '.'
                    box[i][write] = '#'
                    write -= 1
        return [[box[m - 1 - i][j] for i in range(m)] for j in range(n)]