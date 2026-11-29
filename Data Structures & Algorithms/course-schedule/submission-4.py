class Solution:
	def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
		adj = defaultdict(list)
		inDegree = [0 for i in range(numCourses)]
		
		for course, prereq in prerequisites:
			adj[prereq].append(course)
			inDegree[course] += 1
		
		queue = deque([i for i in range(numCourses) if not inDegree[i]])
		count = 0
		
		while queue:
			course = queue.popleft()
			count += 1
			for c in adj[course]:
				inDegree[c] -= 1
				if not inDegree[c]:
					queue.append(c)

		return count == numCourses