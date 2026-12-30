class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        pairs = {}

        for word in strs:
            key = "".join(sorted(word))

            if key in pairs:
                pairs[key].append(word)
            else:
                pairs[key] = [word]
        
        return list(pairs.values())