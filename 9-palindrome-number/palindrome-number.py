class Solution:
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        t = s[::-1]
        for i in range(len(s)):
            if s[i]!=t[i]:
                return False
        return True
        