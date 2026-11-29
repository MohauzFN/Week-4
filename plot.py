import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

data = np.genfromtxt("curve-data.csv", delimiter=",")

def f(x, a, b, c, d):
    return a * x**3 + b * x**2 + c * x + d

xdata = data[:,0]
ydata = data[:,1]
fit = curve_fit(f, xdata, ydata)

a, b, c, d = fit[0]
print(f"Fitted function: y = {a:.4f}x^3 {b:+.4f}x^2 {c:+.4f}x {d:+.4f}")

# Generate x_fit and y_fit for plotting the smooth curve
x_fit = np.linspace(np.min(xdata), np.max(xdata), 200)
y_fit = f(x_fit, a, b, c, d)

# Use consistent variable names (xdata, ydata) and add plt.legend()
plt.scatter(xdata, ydata, label="Original Data", color="blue", alpha=0.7)
plt.plot(x_fit, y_fit, label="Fitted Cubic Curve", color="red", linewidth=2)
plt.title("Original Data vs Fitted Data")
plt.xlabel("Date")
plt.ylabel("Portfolio Value ($)")
plt.legend()
plt.grid(True)
plt.show()