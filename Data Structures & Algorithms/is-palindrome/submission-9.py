class Solution:
    def isPalindrome(self, s: str) -> bool:
        L = 0
        R = len(s) - 1

        while L < R:
            while L < R and not self.isAlphaNum(s[L]):
                L = L + 1
            while L < R and not self.isAlphaNum(s[R]):
                R = R - 1
            
            if s[L].lower() != s[R].lower():
                return False
            
            L = L + 1
            R = R - 1
        
        return True
            
    
    def isAlphaNum(self, c):
        if (ord('A') <= ord(c) <= ord('Z')) or (ord('a') <= ord(c) <= ord('z')) or (ord('0') <= ord(c) <= ord('9')):
            return True
        else:
            return False
        