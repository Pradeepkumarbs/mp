import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from mpl_toolkits.mplot3d import Axes3D

# Create sample n-dimensional data
np.random.seed(0)
data = pd.DataFrame({
    'A': np.random.rand(50),
    'B': np.random.rand(50),
    'C': np.random.rand(50),
    'D': np.random.rand(50)
})

plt.figure()
plt.scatter(data['A'], data['B'])
plt.title("Scatter Plot (A vs B)")
plt.xlabel("A")
plt.ylabel("B")
plt.show()