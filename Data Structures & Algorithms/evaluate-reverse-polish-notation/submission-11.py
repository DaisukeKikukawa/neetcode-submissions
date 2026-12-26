class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        num_stack = []

        for token in tokens:
            if token in "+-*/":
                b = num_stack.pop()
                a = num_stack.pop()

                if token == "+":
                    num_stack.append(a + b)
                elif token == "-":
                    num_stack.append(a - b)
                elif token == "/":
                    num_stack.append(int(a / b))
                else:
                    num_stack.append(a * b)
            else:
                num_stack.append(int(token))
        
        return num_stack[-1]