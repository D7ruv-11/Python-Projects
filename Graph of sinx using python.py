import numpy as np
import matplotlib.pyplot as plt

# Generate x values from -2π to 2π
x = np.linspace(-2 * np.pi, 2 * np.pi, 1000)  # 1000 points for smooth curve

# Calculate y = sin(x)
y = np.sin(x)

# Plot the curve
plt.plot(x, y, label='y = sin(x)', color='blue')

# Add title, labels, and legend
plt.title("Graph of y = sin(x)")
plt.xlabel("x (radians)")
plt.ylabel("y")
plt.legend()

# Add grid
plt.grid(True)

# Show the graph
plt.show() 

