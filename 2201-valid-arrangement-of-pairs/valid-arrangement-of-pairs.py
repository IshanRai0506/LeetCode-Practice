
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Build the graph
        for start, end in pairs:
            graph[start].append(end)
            outdegree[start] += 1
            indegree[end] += 1

        # Find starting node
        start_node = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start_node = node
                break

        # Find Eulerian path
        stack = [start_node]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        path.reverse()

        # Convert nodes into pairs
        ans = []

        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans