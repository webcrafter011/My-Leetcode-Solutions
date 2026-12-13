class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        def shift(char, dig):
            return chr(ord(char) + int(dig))

        res = list(s)

        for i in range(1, n, 2):
            res[i] = shift(res[i - 1], res[i])

        return ''.join(res)
