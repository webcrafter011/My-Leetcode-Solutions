class Solution:
    def matchReplacement(self, s: str, sub: str, given: list[list[str]]) -> bool:
        mappings = defaultdict(set)
        for key, val in given:
            mappings[key].add(val)

        i = 0
        n, m = len(s), len(sub)
        
        while i < n:
            # substring first letter 
            first_sub = sub[0]
            
            if s[i] == first_sub or (
                first_sub in mappings and 
                str(s[i]) in mappings[first_sub]
            ):
                # j = second letter of the substring 
                # k = second letter of s where matching started 
                j = 1
                k = i + 1
                flag = True
                while k < n and j < m:
                    
                    if s[k] != sub[j] and (
                        sub[j] not in mappings or 
                        str(s[k]) not in mappings[sub[j]]
                    ): 
                        flag = False
                        break

                    k += 1
                    j += 1

                
                if flag and j == m: 
                    return True

            i += 1
        
        return False
                    