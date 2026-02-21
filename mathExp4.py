import exprparser as e

tests = [
    "3*(2+5)",
    "1*(2 + 3)",
    "4+( 10/2)",
    "2*(2-1)",
]

for t in tests:
    print(f"{t} = {e.eval_expr(t)}")
