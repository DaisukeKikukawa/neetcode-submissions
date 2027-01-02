class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {'(': ')', '{': '}', '[': ']'}

        for ch in s:
            #open
            if ch in pairs:
                stack.append(ch)
            #close
            else:
                if not stack:
                    return False
                top = stack.pop()
                if pairs[top] != ch:
                    return False

        return len(stack) == 0