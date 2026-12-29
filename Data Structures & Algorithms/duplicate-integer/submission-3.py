class Solution:
    # Time complexity: O(n)
    # Space complexity: O(n)
    def hasDuplicate(self, nums: List[int]) -> bool:
            seen = set(nums)
            return not (len(seen) == len(nums))