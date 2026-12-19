class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operations = ['+', '-', '*', '/']
        stack = []

        for token in tokens:
            if token not in operations: 
                stack.append(int(token))
            elif token in operations:
                if token == "+":
                    a = stack.pop()
                    b = stack.pop()
                    stack.append(int(a+b))
                elif token == "-":
                    a = stack.pop()
                    b = stack.pop()
                    stack.append(int(b-a))
                elif token == "*":
                    a = stack.pop()
                    b = stack.pop()
                    stack.append(int(a*b))
                else:
                    a = stack.pop()
                    b = stack.pop()
                    stack.append(int(b/a))
        return sum(stack)

        