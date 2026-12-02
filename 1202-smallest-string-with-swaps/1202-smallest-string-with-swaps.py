
class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        graph = [[] for _ in range(n)]

        # Build graph
        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        visited = [False] * n
        ans = list(s)

        for i in range(n):
            if not visited[i]:
                stack = [i]
                indices = []
                chars = []

                # Find connected component
                while stack:
                    node = stack.pop()

                    if visited[node]:
                        continue

                    visited[node] = True
                    indices.append(node)
                    chars.append(s[node])

                    for nei in graph[node]:
                        if not visited[nei]:
                            stack.append(nei)

                # Sort indices and characters
                indices.sort()
                chars.sort()

                # Place smallest characters at smallest indices
                for idx, ch in zip(indices, chars):
                    ans[idx] = ch

        return ''.join(ans)
