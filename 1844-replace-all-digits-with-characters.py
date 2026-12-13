class Solution:
    def replaceDigits(self, s: str) -> str:
        chars, digs = [], []
        for i, j in enumerate(s):
            if i % 2 == 0:
                chars.append(j)
            else:
                digs.append(j)
        i = 0
        result = ""
        while i < len(digs):
            result += chars[i]
            ch = ord(chars[i]) + int(digs[i])
            result += chr(ch)
            i += 1

        if len(chars) > len(digs):
            return result + chars[-1]
        return result

c = Solution()
print(c.replaceDigits("a1b2c3d4e"))