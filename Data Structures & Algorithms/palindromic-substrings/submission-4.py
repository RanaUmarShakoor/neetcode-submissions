class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        if n > 1:            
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