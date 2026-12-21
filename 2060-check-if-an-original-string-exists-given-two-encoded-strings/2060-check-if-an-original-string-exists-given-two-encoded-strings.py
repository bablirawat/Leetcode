class Solution(object):
    def possiblyEquals(self, s1, s2):
        memo = {}

        def dfs(i, j, diff):
            if (i, j, diff) in memo:
                return memo[(i, j, diff)]

            if i == len(s1) and j == len(s2):
                return diff == 0

            if i < len(s1) and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, len(s1))):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        memo[(i, j, diff)] = True
                        return True

            if j < len(s2) and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, len(s2))):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        memo[(i, j, diff)] = True
                        return True

            if diff > 0 and j < len(s2) and s2[j].isalpha():
                if dfs(i, j + 1, diff - 1):
                    memo[(i, j, diff)] = True
                    return True

            if diff < 0 and i < len(s1) and s1[i].isalpha():
                if dfs(i + 1, j, diff + 1):
                    memo[(i, j, diff)] = True
                    return True

            if diff == 0 and i < len(s1) and j < len(s2):
                if s1[i] == s2[j] and s1[i].isalpha():
                    if dfs(i + 1, j + 1, 0):
                        memo[(i, j, diff)] = True
                        return True

            memo[(i, j, diff)] = False
            return False

        return dfs(0, 0, 0)