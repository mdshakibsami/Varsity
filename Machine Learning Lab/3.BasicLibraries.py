import math
import statistics as st
import numpy as np
from scipy import integrate, optimize, spatial, stats

data = [12, 15, 18, 15, 22, 25, 15, 30]

# Statistics
print("========== Statistics ==========")
print("Mean: ", st.mean(data))
print("Median: ", st.median(data))
print("Mode: ", st.mode(data))
print("Sample Standard Deviation: ", st.stdev(data))
print("Sample Variance: ", st.variance(data))
print("Population Standard Deviation: ", st.pstdev(data))
print("Population Variance: ", st.pvariance(data))
print("Quantiles: ", st.quantiles(data))

# Math
print("\n===== Math =======")
print(math.sqrt(64))
print(math.log(10))
print(math.log10(20))
print(round(math.exp(1),8))
print(round((math.sin(math.radians(90))),4))
print(math.ceil(4.2), math.floor(4.2))

# Numpy
print("\n========== Numpy ========")
arr = np.array([10,20,30,40,50,60])
print(arr)
print("Zeros:\n",np.zeros((2,3)))
print("Zeros:\n",np.zeros((3,3)))
print("Arange\n", np.arange(0,10,2)) # steps from start to end
print("Linspace: ",np.linspace(0,1,10)) # 10 numbers between start to end


print("Shape:", arr.shape, "\nDimension:", arr.ndim, "\nData Type: ",arr.dtype)

a = np.array([10, 20, 30])
b = np.array([2, 4, 5])
print("Addition (+):", a + b)
print("Subtraction (-):", a - b)
print("Multiplication (*):", a * b)
print("Division (/):", a / b)

print(np.mean(a), np.std(a), np.sum(a), np.min(a), np.max(a))


m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])

print("Dot Product: ", np.dot(m1,m2))
print("Matrix Multiplication: ", m1 @ m2)
print("Inverse Matrix: ", np.linalg.inv(m1))