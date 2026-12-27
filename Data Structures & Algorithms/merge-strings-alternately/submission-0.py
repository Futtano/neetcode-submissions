class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n, m = len(word1), len(word2)
        longest = word1
        if n < m:
            longest = word2
            n, m = m, n

        res = [item for pair in zip(word1, word2) for item in pair]
        res.extend(longest[i] for i in range(m, n))

        return "".join(res)