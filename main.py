import numpy as np
import matplotlib.pyplot as plt

# NumPy computation
arr = np.array([1, 2, 3, 4, 5])
print("Array:", arr)
print("Mean:", np.mean(arr))

# Matplotlib visualization
x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.plot(x, y, label="sin(x)")
plt.xlabel("x values")
plt.ylabel("y values")
plt.title("Simple Sine Wave")
plt.legend()
plt.show()