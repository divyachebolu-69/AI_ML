import numpy as np
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 5, 4, 5])
m, c, lr = 0.0, 0.0, 0.01
for epoch in range(5000):
    error = (m * x + c) - y
    m -= lr * (2 / len(x)) * np.sum(error * x)   
    c -= lr * (2 / len(x)) * np.sum(error)       
mse = np.mean((m * x + c - y) ** 2)
print("slope:", round(float(m), 2), "intercept:", round(float(c), 2), "MSE:", round(float(mse), 3))