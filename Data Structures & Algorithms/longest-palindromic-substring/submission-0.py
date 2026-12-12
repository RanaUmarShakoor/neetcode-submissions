class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        if n > 1:
            dp = [s[0]]

            for i in range(1, n):
                prev = dp[i-1]
                l = 0
                r = i

                while l < r:
                    check = self.checkPalindrome(s[l:r+1])
                    if check:
                        break
                    l += 1
                
                cur = s[l:r+1]
                if len(cur) > len(prev):
                    dp.append(cur)
                else:
                    dp.append(prev)
                
                # print(dp)
            return dp[-1]
        return s
    
    def checkPalindrome(self, s: str) -> bool:
        # print(s)
        if s:
            x = s[::-1]
            # print(s, x)
            return s == x
        return False