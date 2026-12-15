from typing import List

class Solution:
    def _max_heapify(self, i: int, nums: List[int], n: int) -> None:
        while i < n:
            l, r = 2 * i + 1, 2 * i + 2
            if l >= n:
                break

            largest = l
            if r < n and nums[l] < nums[r]:
                largest = r

            if nums[i] >= nums[largest]:
                break

            nums[i], nums[largest] = nums[largest], nums[i]
            i = largest

    def _build_max_heap(self, nums: List[int], n: int) -> None:
        start = (n // 2) - 1
        for i in range(start, -1, -1):
            self._max_heapify(i, nums, n)
            

    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        self._build_max_heap(nums, n)

        for size in range(n-1, 0, -1):
            nums[size], nums[0] = nums[0], nums[size]
            self._max_heapify(0, nums, size)
        return nums
            
