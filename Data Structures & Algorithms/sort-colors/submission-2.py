from typing import List


class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Sort an array containing only 0s, 1s, and 2s in-place using the
        Dutch National Flag (3-way partitioning) algorithm.

        Time Complexity:  O(n) — each element is inspected at most a constant
                          number of times as `p` advances or `e` shrinks.
        Space Complexity: O(1) — swaps are performed in-place using three pointers.
        """
        n = len(nums)

        # Pointer invariants during the loop `while p <= e`:
        #   [0, s)  -> all 0s (confirmed)
        #   [s, p)  -> all 1s (confirmed)
        #   [p, e]  -> uninspected elements to classify
        #   (e, n)  -> all 2s (confirmed)
        s = 0      # Next boundary index for 0s
        p = 0      # Current element under inspection
        e = n - 1  # Next boundary index for 2s (moving left)

        while p <= e:
            if nums[p] == 0:
                # Move 0 into the [0, s) region.
                # Because s <= p, nums[s] was already scanned and is 0 or 1,
                # so advancing both `s` and `p` preserves all invariants.
                nums[s], nums[p] = nums[p], nums[s]
                s += 1
                p += 1
            elif nums[p] == 2:
                # Move 2 into the (e, n) region and shrink the unknown window.
                # Do NOT increment `p`: the element swapped in from `e` is
                # uninspected and must be evaluated on the next iteration.
                nums[p], nums[e] = nums[e], nums[p]
                e -= 1
            else:
                # `nums[p] == 1`: already in the right relative zone [s, p),
                # so simply advance `p`.
                p += 1