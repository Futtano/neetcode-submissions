class Solution:
    # Let n = len(nums)
    # Time complexity: O(n)
    # Space complexity: O(n) 
    def majorityElement(self, nums: List[int]) -> int:
        maj_el = None
        counts = {}

        # 5,5,1,1,1,5,5

        for x in nums:
            counts[x] = 1 + counts.get(x, 0)
            if maj_el is None or counts[maj_el] < counts[x]:
                maj_el = x

        return maj_el
