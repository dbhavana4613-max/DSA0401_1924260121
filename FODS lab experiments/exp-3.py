import numpy as np

house_data = np.array([
    [3, 1500, 200000],
    [5, 2500, 350000],
    [4, 1800, 250000],
    [6, 3000, 450000],
    [5, 2200, 400000]
])

bedrooms = house_data[:, 0]
prices = house_data[:, 2]

average = np.mean(prices[bedrooms > 4])

print("Average Sale Price:", average)
