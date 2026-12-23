class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "}": "{", "]": "["}
        stack = []
        
        for ch in s:
            if ch in pairs:
                if len(stack) == 0:
                    return False
                
                top = stack.pop()
                if top != pairs[ch]:
                    return False
                
            else:
                stack.append(ch)

        return len(stack) == 0 