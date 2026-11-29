class Solution:
	def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
		adj = defaultdict(list)
		inDegree = [0 for i in range(numCourses)]
		
		for course, prereq in prerequisites:
			adj[prereq].append(course)
			inDegree[course] += 1
		
		queue = deque([i for i in range(numCourses) if not inDegree[i]])
		order = []
		
		while queue:
			course = queue.popleft()
			order.append(course)
			for c in adj[course]:
				inDegree[c] -= 1
				if not inDegree[c]:
					queue.append(c)

		return order if len(order) == numCourses else []