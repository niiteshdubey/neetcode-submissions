class Solution:
    def decodeString(self, s: str) -> str:
        i = 0

        def recur():
            nonlocal i
            k = 0
            res = ""
            while i < len(s):
                if s[i].isdigit():
                    k = k * 10 + int(s[i])
                elif s[i] == "[":
                    i += 1
                    res += k * recur()
                    k = 0
                elif s[i] == "]":
                    return res
                else:
                    res += s[i]
                i += 1
            return res
        return recur()