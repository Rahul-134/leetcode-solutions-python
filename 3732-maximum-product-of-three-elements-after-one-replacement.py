from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        l = [abs(i) for i in nums]
        l.sort(reverse=True)
        m1, m2 = l[0], l[1]
        return m1*m2*(10**5)

c = Solution()
print(c.maxProduct([-5,7,0]))