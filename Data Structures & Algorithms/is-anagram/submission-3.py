class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_s = {}
        for n in s:
            if n in hash_s:
                hash_s[n] += 1
            else:
                hash_s[n] = 1
        
        hash_t = {}
        for m in t:
            if m in hash_t:
                hash_t[m] += 1
            else:
                hash_t[m] = 1

        if hash_t == hash_s:
            return True
        else:
            return False