class Solution:
	def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
		adj = defaultdict(list)
		state = [0] * numCourses

		for course, prereq in prerequisites:
			adj[course].append(prereq)

		def dfs(node: int) -> bool:
			if state[node] == 1:
				return False

			if state[node] == 2:
				return True

			state[node] = 1
			
			for c in adj[node]:
				if not dfs(c):
					return False

			state[node] = 2
			return True

		for i in range(numCourses):
			if not dfs(i):
				return False

		return True