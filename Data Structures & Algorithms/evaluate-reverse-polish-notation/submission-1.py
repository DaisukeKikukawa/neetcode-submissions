class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        number_stack = []

        for token in tokens:
            if token in {"+","-","*","/"}:
                b = number_stack.pop()
                a = number_stack.pop()

                if token == "+":
                    number_stack.append(a + b)
                elif token == "-":
                    number_stack.append(a - b)
                elif token == "*":
                    number_stack.append(a * b)
                else:
                    number_stack.append(int(a / b))
            else:
                number_stack.append(int(token))
            
        return number_stack[-1]