class Solution:
    def canFormArray(self, arr: List[int], pieces: List[List[int]]) -> bool:
        mapping = {piece[0]: piece for piece in pieces}
        result = []
        i = 0
        while i < len(arr):
            if arr[i] not in mapping:
                return False
            piece = mapping[arr[i]]
            if arr[i:i + len(piece)] != piece:
                return False
            i += len(piece)
        return True