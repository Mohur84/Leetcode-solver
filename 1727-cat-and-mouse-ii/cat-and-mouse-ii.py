from collections import deque
class Solution:
    def canMouseWin(self, grid: List[str], catJump: int, mouseJump: int) -> bool:
        m, n = len(grid), len(grid[0])
        cells = [(r, c) for r in range(m) for c in range(n) if grid[r][c] != '#']
        idx = {pos: i for i, pos in enumerate(cells)}
        mouse_start = cat_start = food = -1
        for i, (r, c) in enumerate(cells):
            if grid[r][c] == 'M':
                mouse_start = i
            elif grid[r][c] == 'C':
                cat_start = i
            elif grid[r][c] == 'F':
                food = i
        def moves(pos, jump):
            r, c = cells[pos]
            result = [pos]
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                for step in range(1, jump + 1):
                    nr, nc = r + dr * step, c + dc * step
                    if not (0 <= nr < m and 0 <= nc < n) or grid[nr][nc] == '#':
                        break
                    result.append(idx[(nr, nc)])
            return result
        mouse_moves = [moves(i, mouseJump) for i in range(len(cells))]
        cat_moves = [moves(i, catJump) for i in range(len(cells))]
        N = len(cells)
        total = N * N * 2
        degree = [0] * total
        outcome = [0] * total
        reverse = [[] for _ in range(total)]
        def state(mouse, cat, turn):
            return (mouse * N + cat) * 2 + turn
        for mouse in range(N):
            for cat in range(N):
                for turn in range(2):
                    s = state(mouse, cat, turn)
                    if mouse == food:
                        outcome[s] = 1
                    elif cat == food or mouse == cat:
                        outcome[s] = -1
                    elif turn == 0:
                        degree[s] = len(mouse_moves[mouse])
                        for nxt in mouse_moves[mouse]:
                            reverse[state(nxt, cat, 1)].append(s)
                    else:
                        degree[s] = len(cat_moves[cat])
                        for nxt in cat_moves[cat]:
                            reverse[state(mouse, nxt, 0)].append(s)
        queue = deque()
        for s in range(total):
            if outcome[s] != 0:
                queue.append(s)
        while queue:
            s = queue.popleft()
            winner = outcome[s]
            for prev in reverse[s]:
                if outcome[prev] != 0:
                    continue
                turn = prev % 2
                current_player = 1 if turn == 0 else -1
                if winner == current_player:
                    outcome[prev] = winner
                    queue.append(prev)
                else:
                    degree[prev] -= 1
                    if degree[prev] == 0:
                        outcome[prev] = -current_player
                        queue.append(prev)
        return outcome[state(mouse_start, cat_start, 0)] == 1