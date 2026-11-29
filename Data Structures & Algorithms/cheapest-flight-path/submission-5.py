class Solution:
	def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
		dist = [[float("inf") for _ in range(n)] for _ in range(k+2)]
		dist[0][src] = 0

		pq = [(0, src, 0)] # (cost, node, flights)
		maxFlights = k + 1
		adj = defaultdict(list)
		for u, v, cost in flights:
			adj[u].append((v, cost))
		
		while pq:
			cost, node, flights = heapq.heappop(pq)

			if node == dst:
				return cost

			if flights == maxFlights:
				continue

			if cost > dist[flights][node]:
				continue

			for dest, addCost in adj[node]:
				total = cost + addCost
				if total < dist[flights+1][dest]:
					dist[flights+1][dest] = total
					heapq.heappush(pq, (total, dest, flights+1))


		return -1