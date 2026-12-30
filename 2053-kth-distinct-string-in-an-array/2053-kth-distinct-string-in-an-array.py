class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hash_map = {}
        for ch in arr:
            hash_map[ch] = hash_map.get(ch,0) + 1
        res = []
        for key, val in hash_map.items():
            if val == 1:
                res.append(key)
        if k > len(res):
            return ""
        return res[k-1]