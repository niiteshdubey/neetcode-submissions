class Solution:
    def calculate(self, s: str) -> int:
        tot, prev, num = 0, 0, 0
        op = '+'
        for i in range(len(s)):
            if s[i].isdigit():
                num = num * 10 + int(s[i])
            if s[i] in "+-*/" or i == len(s) - 1:
                if op == '+':
                    tot += prev
                    prev = num
                elif op == '-':
                    tot += prev
                    prev = -num
                elif op == '*': prev *= num
                else:
                    if prev < 0:
                        prev = -(-prev // num)
                    else: prev = prev // num

                op = s[i]
                num = 0
        return tot + prev
