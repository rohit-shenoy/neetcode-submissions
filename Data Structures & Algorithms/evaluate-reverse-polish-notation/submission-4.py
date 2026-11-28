class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = [] # stores numbers as int

        for t in tokens:
            if t in ("+", "-", "*", "/"):
                right, left = stack.pop(), stack.pop()

                if t == "+":
                    stack.append(left + right)
                elif t == "*":
                    stack.append(left * right)
                elif t == "-":
                    stack.append(left - right)
                elif t == "/":
                    stack.append(int(left / right))

            else:
                stack.append(int(t))
        
        return stack[0]