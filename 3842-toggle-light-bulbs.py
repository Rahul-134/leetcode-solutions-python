class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = {}
        b = []
        for i in bulbs:
            d[i] = bulbs.count(i)
        for i, j in d.items():
            if j%2 == 1:
                b.append(i)
        return sorted(b)

c = Solution()
print(c.toggleLightBulbs([10, 30, 20, 10]))