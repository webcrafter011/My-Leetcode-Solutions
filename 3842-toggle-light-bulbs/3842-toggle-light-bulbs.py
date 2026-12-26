class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs_mapping = {

        }

        for b in bulbs:
            if b in bulbs_mapping:
                bulbs_mapping[b] = 1 - bulbs_mapping[b]
            else:
                bulbs_mapping[b] = 1
        
        res = []
        for key, val in bulbs_mapping.items():
            if val:
                res.append(key)
        
        return sorted(res)