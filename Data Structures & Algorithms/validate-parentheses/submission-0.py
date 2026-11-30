class Solution:
    def isValid(self, s: str) -> bool:
        st = []

        for i in range(len(s)):
            if s[i] == '(' or s[i] == '[' or s[i] == '{':
                st.append(s[i])
            else:
                if len(st) > 0:
                    c = st.pop()
                    if c == '(' and s[i] == ')':
                        pass
                    elif c == '[' and s[i] == ']':
                        pass
                    elif c == '{' and s[i] == '}':
                        pass
                    else:
                        return False
                else :
                    return False
        
        return True if len(st) == 0 else False