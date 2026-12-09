class Solution:
    # Let n = len(strs) and k be the max length of a string in strs
    # Time complexity: O(n*k) (worst case)
    # Space complexity: O(26*n) = O(n)
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freqs = defaultdict(list)

        for s in strs:
            signature = [0] * 26
            for ch in s:
                signature[ord(ch) - ord("a")] += 1
            freqs[tuple(signature)].append(s)

        return list(freqs.values())