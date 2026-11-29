class Solution:
    # Time complexity: O((V + E) logV)
    # Space complexity: O(V + E)
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # times[i] = [u_i, v_i, time_i]
        adj = defaultdict(list)
        arrivals = {i: float("inf") for i in range(1, n+1)} # O(V)
        arrivals[k] = 0 

        for u, v, time in times: # O(E)
            adj[u].append((v, time))


        pq = [(0, k)] # (time, nodeID)	

        while pq:
            t, node = heapq.heappop(pq) # O(logV) per node pop, at most V pops

            if t > arrivals[node]:
                continue

            for neigh, dt in adj[node]: # runs at most O(E) 
                total = t + dt
                if total < arrivals[neigh]:
                    arrivals[neigh] = total
                    heapq.heappush(pq, (total, neigh)) # O(logv) per pop, runs at most E times

        max_time = max(arrivals.values())
        return max_time if max_time != float("inf") else -1