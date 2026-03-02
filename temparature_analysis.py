# Task 1: Create an Array and Basic Math
# Problem: A weather station recorded temperatures (in Celsius) for 5 days: 22, 25, 28, 24, 26

# Requirements:

# Create a NumPy array called temps_celsius with these values
# Convert all temperatures to Fahrenheit using: F = C × 1.8 + 32
# Print both Celsius and Fahrenheit arrays
# Calculate the average temperature in Fahrenheit

import numpy as np
# temp_Celsious = np.array([22,25,28,24,26])
# temp_Fahrenheit = temp_Celsious * 1.8 + 32
# print(temp_Celsious)
# print(temp_Fahrenheit)
# avg = temp_Fahrenheit.mean()
# print(avg)

# Task 2: Array Shape and Statistics
# Problem: You have 12 test scores stored in an array: np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

# Requirements:

# Print the shape of this array
# Find the total number of elements in the array
# Calculate the highest score
# Calculate the lowest score
# Calculate the range (difference between highest and lowest)

# my_array = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
# print(my_array.shape)
# total = len(my_array)
# highest_Score = my_array.max()
# lowest_score = my_array.min()
# range = highest_Score - lowest_score
# print(total)
# print(highest_Score)
# print(lowest_score)
# print(range)

# Task 3: Performance Comparison
# Problem: Compare NumPy array performance against Python lists for a simple calculation.

# Requirements:

# Create a NumPy array with numbers from 1 to 50000 using np.arange(1, 50001)
# Create a Python list with the same numbers using list(range(1, 50001))
# Calculate the sum using NumPy's np.sum()
# Calculate the sum using Python's sum()
# Measure and print the time taken for both operations
# Calculate how many times faster NumPy is

my_array = np.arange(1,50001)
print(my_array)
my_list = list(range(1, 50001))
print(my_list)
import time

import numpy as np
import time

# Large array
arr = np.random.rand(10_000_000)

# -------- NumPy sum --------
start_np = time.time()
numpy_sum = np.sum(arr)
end_np = time.time()
numpy_time = end_np - start_np

# -------- Python sum --------
start_py = time.time()
python_sum = sum(arr)
end_py = time.time()
python_time = end_py - start_py

# -------- Speed comparison --------
faster = python_time / numpy_time

# -------- Results --------
print("NumPy sum:", numpy_sum)
print("Python sum:", python_sum)

print("NumPy time:", numpy_time)
print("Python time:", python_time)

print("NumPy is", faster, "times faster than Python sum")

