class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]
        else:
            dp = [nums[0], max(nums[0], nums[1])]

            for i in range(2, n):
                x = max(dp[i-1], dp[i-2] + nums[i])
                dp.append(x)

            return dp[-1]

        