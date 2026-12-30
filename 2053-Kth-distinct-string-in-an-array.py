class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = {}
        for i in arr:
            d[i] = arr.count(i)
        for i, j in d.items():
            if j==1:
                k -= 1
            if k == 0:
                return i
        return ""

c = Solution()
print(c.kthDistinct(["d","b","c","b","c","a"], 2))