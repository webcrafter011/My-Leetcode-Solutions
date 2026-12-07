class Solution:
    def minimumBuckets(self, s: str) -> int:
        if 'HHH' in f'H{s}H':
            return -1
        
        return s.count('H') - s.count('H.H')