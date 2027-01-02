class Solution:
    def secondHighest(self, s: str) -> int:
        res = set()
        for ch in s:
            if ch.isdigit():
                res.add(int(ch))
        res = list(res)
        if len(res) < 2:
            return -1
        maxi = max(res)
        res.remove(maxi)
        return max(res)