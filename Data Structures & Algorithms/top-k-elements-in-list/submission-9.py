class Solution:
    # Let n = len(nums)
    # Time: O(n)
    # Space: O(n)
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        # [1,1,3,2,2,2], k = 3
        # [1], k = 1
        
        if k == n:
            return nums
        
        freq_buckets = [[] for _ in range(n+1)] # O(n) space and time
        freq = {}
        res = []

        for x in nums: # O(n) space and time
            freq[x] = 1 + freq.get(x, 0)

        for x, count in freq.items(): # O(n) space and time
            freq_buckets[count].append(x)

        for bucket in reversed(freq_buckets): # O(k) space and time
            for el in bucket:
                if len(res) == k:
                    return res
                res.append(el)

        return res
