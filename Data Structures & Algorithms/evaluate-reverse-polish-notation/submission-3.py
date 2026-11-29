class Solution:

    def summation(self, num1, num2) -> int:
        return num1 + num2
    def multiplication(self, num1, num2) -> int:
        return num1 * num2
    def subtraction(self, num1, num2) -> int:
        return num1 - num2
    def division(self, num1, num2) -> int:
        return int(num1 / num2)

    def evalRPN(self, tokens: List[str]) -> int:
        operators = {
            '+': lambda x,y : self.summation(x,y),
            '-': lambda x,y : self.subtraction(x,y),
            '*': lambda x,y : self.multiplication(x,y),
            '/': lambda x,y : self.division(x,y)
            }
        stack = []
        for element in tokens:
            if element.lstrip('-').isdigit():
                stack.append(int(element))
            elif element in operators:
                num2 = stack.pop()
                num1 = stack.pop()
                res = operators[element](num1,num2)
                stack.append(res)
            else:
                raise ValueError()
        return stack.pop()