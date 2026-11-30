class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # s = set(nums)
        # longest = 0

        # for n in s:
        #      if (n - 1) not in s:
        #         length = 1
        #         while (n + length) in s:
        #             length = length + 1
        #         longest = max(length, longest)
        # return longest

        mp = defaultdict(int)
        res = 0

        for num in nums:
            if not mp[num]:
                mp[num] = mp[num - 1] + mp[num + 1] + 1
                mp[num - mp[num - 1]] = mp[num]
                mp[num + mp[num + 1]] = mp[num]
                res = max(res, mp[num])
        return res