class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {}
        for i, j in enumerate(nums):
            d[j] = i
        for i in operations:
            if i[0] in d.keys():
                nums[d.get(i[0])] = i[1]
                d[i[1]] = d.get(i[0])
        return nums

c = Solution()
print(c.arrayChange([1,2], [[1,3],[2,1],[3,2]]))