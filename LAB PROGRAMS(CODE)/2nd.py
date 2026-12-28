import numpy as np

# Sales data of 3 products
sales = np.array([
    [100, 200, 300],
    [150, 250, 350],
    [200, 300, 400]
])

# Calculate average price
avg = np.mean(sales)

print("Average Price:", avg)
