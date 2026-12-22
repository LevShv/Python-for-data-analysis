import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

weights = [20, 30, 40, 25, 15, 35, 10, 45, 50, 20]
values  = [40, 60, 70, 50, 30, 65, 20, 80, 90, 35]

c = -np.array(values, dtype=float)
A = np.array([weights], dtype=float)

constraints = LinearConstraint(A, -np.inf, 100)
bounds = Bounds(np.zeros(10), np.ones(10))
integrality = np.ones(10)

res = milp(c=c, constraints=constraints,
           bounds=bounds, integrality=integrality)

print("x =", res.x.astype(int))
print("Суммарный вес:", int(np.dot(weights, res.x)))
print("Максимальная ценность:", int(-res.fun))