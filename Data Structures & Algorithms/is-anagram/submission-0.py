class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_table_s = {}
        hash_table_t = {}

        for ch in s:
            if ch in hash_table_s:
                hash_table_s[ch] += 1
            else:
               hash_table_s[ch] = 1

        
        for ch in t:
            if ch in hash_table_t:
                hash_table_t[ch] += 1
            else:
               hash_table_t[ch] = 1

        if hash_table_s == hash_table_t:
            return True
        else:
            return False