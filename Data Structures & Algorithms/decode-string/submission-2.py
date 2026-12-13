class Solution:
    def decodeString(self, s: str) -> str:
        st = []
        for c in s:
            if c != ']':
                st.append(c)
            else:
                res = ""
                k = ""
                while st and st[-1] != '[':
                    res = st.pop() + res
                if st and st[-1] == '[': st.pop()
                while st and st[-1].isdigit():
                    k = st.pop() + k
                res = res * int(k)
                st.append(res)
        return "".join(st)
        