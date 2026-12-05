class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        adj = {
            'a': ['z', 'b'],
            'z': ['a', 'y']
        }

        for c in s:
            if c == 'a' or c == 'z':
                if st and (st[-1] in adj[c]):
                    st.pop()
                else:
                    st.append(c)
                continue

            if st and (ord(st[-1]) == (ord(c) - 1) or ord(st[-1]) == (ord(c) + 1)):
                st.pop()
            else:
                st.append(c)
        
        return ''.join(st)
