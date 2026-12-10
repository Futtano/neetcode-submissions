class Solution:
    # Let n = len(nums)
    # Time complexity: O(n)
    # Space complexity: O(1)
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        d = 0

        for i in range(n):
            if nums[i] == val:
                d += 1
            else:
                nums[i-d] = nums[i]

        return n - d