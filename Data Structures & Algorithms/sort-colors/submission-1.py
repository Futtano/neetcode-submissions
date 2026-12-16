class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        s, p, e = 0, 0, n-1

        while p <= e:
            # nums[p] = new element to process
            if nums[p] == 0: 
                nums[s], nums[p] = nums[p], nums[s] # swap
                s += 1 # new element in 0 partition
                p += 1 # we can advance p since [0, p) have already been scanned therefore they must be 0 or 1
            elif nums[p] == 2:
                nums[e], nums[p] = nums[p], nums[e]
                e -= 1 # grow (e, n) storing twos
                # DO NOT ADVANCE p as the new element comes from a bigger index and still needs to be inspected
            else: # nums[p] is a 1, advance p
                p += 1
