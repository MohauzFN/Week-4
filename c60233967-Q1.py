import numpy as np
import sympy as sp
from sympy.abc import x
from sympy import *


#a
#i
array = np.loadtxt("input.csv", delimiter=",", ndmin=2)
M = sp.Matrix(array)
f = M[0, 0]*sp.cos(M[1, 0]*x + M[2, 0]) + M[3, 0]*sp.exp(-M[4, 0]*x)
print(f.subs(x, 7))

#ii

g = (f.diff(x)).diff(x)
print(g)

#iii
h = Integral(f,x)
i = h.subs(x, 2*sp.sqrt(10)) - h.subs(x, sp.pi)

#b

#i

A = sp.Matrix(array[:,1:])
pprint(A)
pprint(A**4)
pprint(A.det())
pprint(A**-1)
pprint(A.eigenvals())
pprint(A.eigenvects())