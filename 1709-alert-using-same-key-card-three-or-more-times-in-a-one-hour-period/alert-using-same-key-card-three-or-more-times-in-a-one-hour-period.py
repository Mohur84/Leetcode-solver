from collections import defaultdict
class Solution:
    def alertNames(self, keyName: List[str], keyTime: List[str]) -> List[str]:
        records = defaultdict(list)
        for name, time in zip(keyName, keyTime):
            h, m = map(int, time.split(':'))
            records[name].append(h * 60 + m)
        result = []
        for name, times in records.items():
            times.sort()
            for i in range(len(times) - 2):
                if times[i + 2] - times[i] <= 60:
                    result.append(name)
                    break
        return sorted(result)