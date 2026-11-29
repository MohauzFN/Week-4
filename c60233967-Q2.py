import sympy as sp
from sympy.abc import x
f = sp.exp(x) - 5*x**2 + 6*x**3 - 4 - sp.sin(x**2 + 3)
g = f.diff(x)

x0 = 0.0
x1 = float("inf")
dif = 1e-6

while abs(x0 - x1) > dif:
    x1 = x0
    x0 = x0 - float(f.subs(x, x0) / g.subs(x, x0))
    print(x0)
print(f"Root: {x0}")