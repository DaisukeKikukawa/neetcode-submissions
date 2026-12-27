class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        longest = 0

        for right in range(len(s)):
            while s[right] in seen:          # 重複がある間
                seen.remove(s[left])         #   左端の文字を窓から出す
                left += 1                    #   左端を1つ進める
            seen.add(s[right])               # 重複が消えたので入れる
            longest = max(longest, right - left + 1)

        return longest