class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for i in range(len(tokens)):
            if tokens[i] == '+':
                v1 = int(st.pop())
                v2 = int(st.pop())
                st.append(v1 + v2)
            elif tokens[i] == '-':
                v1 = int(st.pop())
                v2 = int(st.pop())
                st.append(v2 - v1)
            elif tokens[i] == '*':
                v1 = int(st.pop())
                v2 = int(st.pop())
                st.append(v1 * v2)
            elif tokens[i] == '/':
                v1 = int(st.pop())
                v2 = int(st.pop())
                res = int(v2 / v1)
                st.append(res)
            else:
                st.append(int(tokens[i]))
        
        return int(st.pop())