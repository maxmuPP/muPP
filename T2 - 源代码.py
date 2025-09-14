class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        a=len(haystack)
        b=len(needle)
        c=needle[0]
        for i in range(a-b):
            if haystack[i]==c:
                num=i+b
                d=haystack[i:num]
                if d==needle:
                    return i
        return -1