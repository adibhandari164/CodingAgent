# calculator/pkg/calculator.py

class Calculator:
    def __init__(self):
        self.operators = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }
        self.precedence = {
            "+": 1,
            "-": 1,
            "*": 2,
            "/": 2,
        }

    def evaluate(self, expression):
        if not expression or expression.isspace():
            return None
        tokens = expression.strip().split()
        return self._evaluate_infix(tokens)

    def _evaluate_infix(self, tokens):
        values = []
        ops = []

        def apply_op():
            op = ops.pop()
            b = values.pop()
            a = values.pop()
            values.append(self.operators[op](a, b))

        i = 0
        while i < len(tokens):
            token = tokens[i]

            if token.isdigit() or (token.startswith('-') and token[1:].isdigit()):
                values.append(float(token))
            elif token == '(':
                ops.append(token)
            elif token == ')':
                while ops[-1] != '(':
                    apply_op()
                ops.pop()  # Pop '('
            elif token in self.operators:
                while (ops and ops[-1] != '(' and
                       self.precedence.get(ops[-1], 0) >= self.precedence.get(token, 0)):
                    apply_op()
                ops.append(token)
            else:
                raise ValueError(f"invalid token: {token}")
            i += 1

        while ops:
            apply_op()

        if len(values) != 1:
            raise ValueError("invalid expression")

        return values[0]
