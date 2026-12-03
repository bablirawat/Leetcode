
from collections import defaultdict, deque

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        groupGraph = defaultdict(list)
        itemGraph = defaultdict(list)

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:

                if group[i] == group[prev]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        def topo(graph, indegree, size):
            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return result if len(result) == size else []

        groupOrder = topo(groupGraph, groupIndegree, m)
        itemOrder = topo(itemGraph, itemIndegree, n)

        if not groupOrder or not itemOrder:
            return []

        groupedItems = defaultdict(list)

        for item in itemOrder:
            groupedItems[group[item]].append(item)

        ans = []

        for g in groupOrder:
            ans.extend(groupedItems[g])

        return ans
