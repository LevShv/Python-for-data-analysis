import numpy as np
from scipy.optimize import minimize

mu = np.array([0.10, 0.12, 0.15])
sigma = np.array([
    [0.04, 0.01, 0.00],
    [0.01, 0.09, 0.02],
    [0.00, 0.02, 0.16]
])

def objective(w):
    return w @ sigma @ w

def budget_constraint(w):
    return np.sum(w) - 1.0

def return_constraint(w):
    return mu @ w - 0.12

constraints = [
    {'type': 'eq', 'fun': budget_constraint},
    {'type': 'ineq', 'fun': return_constraint}
]

bounds = [(0, None), (0, None), (0, None)]
w0 = np.array([1/3, 1/3, 1/3])

res = minimize(
    objective,
    w0,
    method='SLSQP',
    bounds=bounds,
    constraints=constraints,
    options={'disp': True}
)

print("Оптимальные веса w:", res.x)
print("Дисперсия портфеля:", res.fun)
print("Ожидаемая доходность:", mu @ res.x)
print("Сумма весов:", np.sum(res.x))