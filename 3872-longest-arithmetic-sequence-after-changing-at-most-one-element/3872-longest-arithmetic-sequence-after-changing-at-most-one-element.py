
class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)

        if n <= 3:
            return n

        ans = 3

        for i in range(n):
            pass

        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        for i in range(n - 2, -1, -1):
            if i + 2 < n and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(max(left), max(right))

        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]

                if diff % 2 == 0:
                    d = diff // 2
                    length = 3

                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                        length += left[i - 1] - 1

                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        length += right[i + 1] - 1

                    ans = max(ans, length)

        return min(ans, n)
