class Solution:
    def calculate(self, s: str) -> int:
        st = []
        op = '+'
        num = 0
        for i in range(len(s)):
            if s[i].isdigit():
                num = num * 10 + int(s[i])
            if s[i] in  "+-/*" or i == len(s) - 1:
                # first use prev op
                if op == '+': st.append(num)
                if op == '-': st.append(-num)
                if op == '/': st.append(int(st.pop() / num))
                if op == '*': st.append(int(st.pop() * num))

                op = s[i]
                num = 0
            
        return sum(st)