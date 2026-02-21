import operator

# Define lambda-based operators
OPS = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': lambda a, b: a / b if b != 0 else float('inf'),
}

def eval_expr(expr):
    
    expr = expr.replace(' ', '')  # remove spaces

    # Base case: number (int or float)
    try:
        return float(expr)
    except ValueError:
        pass

    #  Handle parentheses first
    if '(' in expr:
        start = expr.rfind('(')
        end = expr.find(')', start)
        sub_result = eval_expr(expr[start + 1:end])
        new_expr = expr[:start] + str(sub_result) + expr[end + 1:]
        return eval_expr(new_expr)

    #  Operator precedence
    for op in ('+', '-', '*', '/'):
        parts = split_expression(expr, op)
        if parts:
            left, right = parts
            return OPS[op](eval_expr(left), eval_expr(right))

    raise ValueError(f"Invalid expression: {expr}")


def split_expression(expr, op):
    """Split expression at the top-level operator (not inside parentheses)."""
    depth = 0
    for i in range(len(expr) - 1, -1, -1):
        ch = expr[i]
        if ch == ')': depth += 1
        elif ch == '(': depth -= 1
        elif depth == 0 and ch == op:
            return expr[:i], expr[i+1:]
    return None
