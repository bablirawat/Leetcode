
class Solution(object):
    def validArrangement(self, pairs):
        from collections import defaultdict

        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Build directed graph
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        # Find starting node
        start = pairs[0][0]

        for node in graph:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        # Hierholzer's Algorithm
        result = []

        def dfs(node):
            while graph[node]:
                nxt = graph[node].pop()
                dfs(nxt)

            result.append(node)

        dfs(start)

        result.reverse()

        # Convert nodes into pairs
        ans = []

        for i in range(len(result) - 1):
            ans.append([result[i], result[i + 1]])

        return ans
