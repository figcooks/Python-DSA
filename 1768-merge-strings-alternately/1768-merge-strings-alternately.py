class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        length = min(len(word1),len(word2))

        s = []
        for i in range(length):
            s.append(word1[i])
            s.append(word2[i])

        s.append(word1[length:])
        s.append(word2[length:])

        return ''.join(s)