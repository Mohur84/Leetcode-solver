from collections import Counter
class Solution:
    def minimumTeachings(self, n: int, languages: List[List[int]], friendships: List[List[int]]) -> int:
        language_sets = [set(lang) for lang in languages]
        need_teaching = set()
        for u, v in friendships:
            u -= 1
            v -= 1
            if not language_sets[u].intersection(language_sets[v]):
                need_teaching.add(u)
                need_teaching.add(v)
        if not need_teaching:
            return 0
        freq = Counter()
        for person in need_teaching:
            for lang in language_sets[person]:
                freq[lang] += 1
        return len(need_teaching) - max(freq.values(), default=0)