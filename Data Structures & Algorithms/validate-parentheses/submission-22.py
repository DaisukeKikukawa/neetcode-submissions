class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {'(': ')', '{': '}', '[': ']'}
        stack = []

        for ch in s:
            if ch in pairs:
                stack.append(ch)
            else:
                if not stack:
                    return False
                top = stack.pop()
                if pairs[top] != ch:
                    return False

        return len(stack) == 0