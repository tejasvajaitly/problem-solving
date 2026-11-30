class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {}

        for c in s:
            hashmap[c] = hashmap.get(c, 0) + 1

        for c in t:
            if hashmap.get(c,0) > 0:
                hashmap[c] = hashmap[c] - 1
            else:
                return False
        
        for key in hashmap:
            if hashmap.get(key,0) > 0:
                return False
        
        return True
        

        