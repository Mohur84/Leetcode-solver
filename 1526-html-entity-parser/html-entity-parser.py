class Solution:
    def entityParser(self, text):
        entities = {
            "&quot;": '"',
            "&apos;": "'",
            "&amp;": "&",
            "&gt;": ">",
            "&lt;": "<",
            "&frasl;": "/"
        }
        result = []
        i = 0
        n = len(text)
        while i < n:
            if text[i] == '&':
                j = i
                while j < n and j - i <= 7 and text[j] != ';':
                    j += 1
                if j < n and text[j] == ';':
                    entity = text[i:j + 1]
                    if entity in entities:
                        result.append(entities[entity])
                        i = j + 1
                        continue
            result.append(text[i])
            i += 1
        return ''.join(result)