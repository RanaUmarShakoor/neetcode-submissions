class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        dp = {}
    
        def backtrack(nums):
            if not nums:
                return {()}
            
            if nums in dp:
                return dp[nums]
            
            res = {nums}
            for i in range(len(nums)):
                res |= backtrack(nums[:i] + nums[i+1:])
            dp[nums] = res
            return res
        
        return [list(s) for s in backtrack(tuple(nums))]