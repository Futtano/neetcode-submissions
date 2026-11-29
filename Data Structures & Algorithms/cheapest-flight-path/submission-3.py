class Solution:
	def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
		cost = [float("inf")] * n
		cost[src] = 0

		for _ in range(k + 1):
			nextCost = cost.copy()

			for s, d, c in flights:
				candidate = cost[s] + c
				if candidate < nextCost[d]:
					nextCost[d] = candidate
			cost = nextCost
		
		
		return cost[dst] if cost[dst] != float("inf") else -1
		