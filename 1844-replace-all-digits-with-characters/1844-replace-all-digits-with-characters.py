
class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ""
        char = "abcdefghijklmnopqrstuvwxyz"
        idx = 0
        for i in range(len(s)):
            if s[i] in char:
                res += s[i]
                idx = char.index(s[i])
            else:
                res += char[idx + int(s[i])]

        return res
