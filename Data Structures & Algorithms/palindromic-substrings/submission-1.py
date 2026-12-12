class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        if n > 1:
            # subs = set()

            # for i in range(n):
            #     l = 0
            #     r = i
            #     while l <= r:
            #         subs.add((l, r))
            #         l += 1
            # # print(subs)
            # count = 0
            # for x in list(subs):
            #     if self.checkPalindrome(s[x[0]:x[1]+1]):
            #         count += 1
            # return count


            
            dp = [1]

            for i in range(1, n):
                count = 1
                l = i - 1
                r = i
                while l >= 0:
                    if self.checkPalindrome(s[l:r+1]):
                        count += 1
                    l -= 1
                dp.append(dp[-1] + count)

            return dp[-1]

        return 1


    def checkPalindrome(self, s: str) -> bool:
        if s:
            x = s[::-1]
            return s == x
        return False