class Solution:
    # Let minLen be the minimum length string among strs,
    # and denote it with L when all the strings are equal length
    # let n = len(strs) be the total number of strings
    # Time complexity: O(minLen*n) = O(n*L) when all the strings are equal length
    # Space complexity: O(1)
    def longestCommonPrefix(self, strs: List[str]) -> str:
        minLen = min(len(s) for s in strs)
        
        for i in range(minLen):
            ch = strs[0][i]
            for s in strs:
                if s[i] != ch:
                    return s[:i]
            
        
        return strs[0][:minLen]
