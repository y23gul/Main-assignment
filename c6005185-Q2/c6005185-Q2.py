import sympy
from sympy import sin, exp, diff
from sympy.abc import x

aa = int(input("Insert starting integer value: "))

f = sin(x**2 + 3) - exp(x) + 5*x**3 - 6*x**2 + 4

df = diff(f, x)

def NR(x0):
    xn = float(x0)

    for i in range(30):
        f_val = float(f.subs(x, xn).evalf())
        df_val = float(df.subs(x, xn).evalf())

        xn = xn - (f_val / df_val)

    return xn


randguess = [aa]

print("Newton-Raphson Solutions:")
for y in randguess:
    root = NR(y)
    print(f"Starting guess:{y:4.1f} \nRoot: x ≈ {root:.5f}")
