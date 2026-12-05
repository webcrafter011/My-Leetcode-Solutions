class Solution:
    def resultingString(self, s: str) -> str:
        st = []

        for c in s:
            if c == 'a':
                if st and (st[-1] == 'z' or st[-1] == 'b'):
                    st.pop()
                    continue
                st.append(c)
                continue
            if c == 'z':
                if st and (st[-1] == 'a' or st[-1] == 'y'):
                    st.pop()
                    continue
                st.append(c)
                continue

            if st and (ord(st[-1]) == (ord(c) - 1) or ord(st[-1]) == (ord(c) + 1)):
                st.pop()
            else:
                st.append(c)
        
        return ''.join(st)
