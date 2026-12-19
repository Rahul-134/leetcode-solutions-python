class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        s_new = ""
        for i in words:
            s_new += i
            if s_new == s:
                return True
        return False

c = Solution()
print(c.isPrefixString("iloveleetcode", ["i","love","leetcode","apples"]))