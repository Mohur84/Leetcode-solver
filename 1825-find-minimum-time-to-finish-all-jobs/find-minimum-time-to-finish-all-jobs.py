class Solution:
    def minimumTimeRequired(self, jobs: List[int], k: int) -> int:
        jobs.sort(reverse=True)
        workers = [0] * k
        left, right = max(jobs), sum(jobs)
        def can_finish(limit):
            workers[:] = [0] * k
            def backtrack(index):
                if index == len(jobs):
                    return True
                seen = set()
                for i in range(k):
                    if workers[i] in seen:
                        continue
                    seen.add(workers[i])
                    if workers[i] + jobs[index] <= limit:
                        workers[i] += jobs[index]
                        if backtrack(index + 1):
                            return True
                        workers[i] -= jobs[index]
                    if workers[i] == 0:
                        break
                return False
            return backtrack(0)
        while left < right:
            mid = (left + right) // 2
            if can_finish(mid):
                right = mid
            else:
                left = mid + 1
        return left