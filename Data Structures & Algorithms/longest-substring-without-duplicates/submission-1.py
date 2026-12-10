class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashset = set()
        L = 0
        res = float('-inf')


        for R in range(len(s)):
            if s[R] in hashset:
                while s[R] in hashset and L <= R:
                    hashset.remove(s[L])
                    L = L + 1
                    
            
            hashset.add(s[R])
            res = max(res, R - L + 1)

        return 0 if res == float('-inf') else res