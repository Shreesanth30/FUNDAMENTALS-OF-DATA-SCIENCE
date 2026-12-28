import numpy as np

# House data: Bedrooms, Square Feet, Sale Price
house_data = np.array([
    [3, 1200, 200000],
    [5, 1800, 350000],
    [4, 1500, 250000],
    [6, 2200, 450000],
    [5, 2000, 400000]
])

# Select houses with more than 4 bedrooms
selected = house_data[house_data[:, 0] > 4]

# Calculate average sale price
avg = np.mean(selected[:, 2])

print("Average Sale Price:", avg)
