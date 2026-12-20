class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        ans = 0

        for i in range(n):
            mini = maxi = nums[i]

            for j in range(i, n):
                mini = min(mini, nums[j])
                maxi = max(maxi, nums[j])

                ans += maxi - mini

        return ans