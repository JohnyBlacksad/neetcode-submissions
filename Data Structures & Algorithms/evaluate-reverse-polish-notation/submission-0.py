class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        mapping = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }

        for i in tokens:
            if i not in mapping:
                stack.append(int(i))
            else:
                b, a = stack.pop(), stack.pop()
                stack.append(int(mapping[i](a, b)))
        
        return stack.pop()