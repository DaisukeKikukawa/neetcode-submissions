class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_hash = {}
        t_hash = {}

        for ch in s:
            if ch in s_hash:
                s_hash[ch] += 1
            else:
                s_hash[ch] = 0
        
        for ch in t:
            if ch in t_hash:
                t_hash[ch] += 1
            else:
                t_hash[ch] = 0

        return s_hash == t_hash