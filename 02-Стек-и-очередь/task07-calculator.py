class Calculator:
    def __init__(self):
        self.precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
        self.right_associative = {'^'}

    def infix_to_postfix(self, expression):
        output = []
        stack = []
        tokens = self._tokenize(expression)
        
        for token in tokens:
            if self._is_number(token):
                output.append(token)
            elif token in self.precedence:
                while (stack and 
                       stack[-1] != '(' and 
                       stack[-1] in self.precedence and
                       (self.precedence[stack[-1]] > self.precedence[token] or
                        (self.precedence[stack[-1]] == self.precedence[token] and 
                         token not in self.right_associative))):
                    output.append(stack.pop())
                stack.append(token)
            elif token == '(':
                stack.append(token)
            elif token == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                if stack:
                    stack.pop()
        
        while stack:
            output.append(stack.pop())
        
        return output

    def evaluate_postfix(self, postfix):
        stack = []
        
        for token in postfix:
            if self._is_number(token):
                stack.append(float(token))
            else:
                if len(stack) < 2:
                    raise ValueError("Некорректное выражение")
                b = stack.pop()
                a = stack.pop()
                
                if token == '+':
                    stack.append(a + b)
                elif token == '-':
                    stack.append(a - b)
                elif token == '*':
                    stack.append(a * b)
                elif token == '/':
                    if b == 0:
                        raise ZeroDivisionError("Деление на ноль")
                    stack.append(a / b)
                elif token == '^':
                    stack.append(a ** b)
        
        if len(stack) != 1:
            raise ValueError("Некорректное выражение")
        
        return stack[0]

    def calculate(self, expression):
        postfix = self.infix_to_postfix(expression)
        print(f"Инфиксная: {expression}")
        print(f"Постфиксная: {' '.join(postfix)}")
        result = self.evaluate_postfix(postfix)
        print(f"Результат: {result}")
        return result

    def _tokenize(self, expression):
        tokens = []
        current_number = ""
        
        for char in expression:
            if char.isdigit() or char == '.':
                current_number += char
            else:
                if current_number:
                    tokens.append(current_number)
                    current_number = ""
                if char in "+-*/^()":
                    tokens.append(char)
        
        if current_number:
            tokens.append(current_number)
        
        return tokens

    def _is_number(self, token):
        try:
            float(token)
            return True
        except ValueError:
            return False


if __name__ == "__main__":
    calc = Calculator()
    
    test_expressions = [
        "3+5",
        "3+5*2",
        "(3+5)*2",
        "10-2*3",
        "100/5+20",
        "2^3^2",
        "(2+3)*(4+5)",
        "15/(7-(1+1))*3",
    ]
    
    for expr in test_expressions:
        try:
            print(f"\n{'='*40}")
            calc.calculate(expr)
        except Exception as e:
            print(f"Ошибка: {e}")
