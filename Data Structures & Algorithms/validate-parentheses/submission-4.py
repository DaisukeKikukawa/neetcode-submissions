class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {'(': ')', '{': '}', '[': ']'}
        stack = []

        for ch in s:
            if ch in pairs.values():
                if len(stack) == 0:
                    return False
                top = stack.pop()
                if pairs[top] != ch:
                    return False
            else:
                stack.append(ch)

        return len(stack) == 0