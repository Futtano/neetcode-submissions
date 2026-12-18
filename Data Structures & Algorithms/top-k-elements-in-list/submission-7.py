class Solution:
    # Let n = len(nums)
    # Time: O(nlogk)
    # Space: O(n+k)
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = [] # stores the k most frequent, root is the k-th most frequent when len(heap) == k
        freq = {} # to keep track of item counts

        for x in nums:
            freq[x] = 1 + freq.get(x, 0)

        for x, count in freq.items():
            if len(heap) == k and count > heap[0][0]: # new k-th most frequent
                heapq.heapreplace(heap, (count, x))
            elif len(heap) < k: # fill up the heap
                heapq.heappush(heap, (count, x))

        return [x for _, x in heap]