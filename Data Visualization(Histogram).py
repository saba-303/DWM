import numpy as np
import matplotlib.pyplot as plt

# Take dataset as input
data = list(map(int, input("Enter numbers separated by space: ").split()))

# Take number of bins from user
N = int(input("Enter number of bins: "))

# Step 1: Sort the data
data_sorted = sorted(data)

# Step 2: Divide into N bins
bin_size = len(data_sorted) // N
bins = [data_sorted[i:i+bin_size] for i in range(0, len(data_sorted), bin_size)]

print("Original Bins:", bins)

# Bin by Mean
bins_mean = [[int(np.mean(b)) for _ in b] for b in bins]

# Bin by Median
bins_median = [[int(np.median(b)) for _ in b] for b in bins]

# Bin by Boundary
bins_boundary = []
for b in bins:
    left, right = b[0], b[-1]
    new_bin = [left if abs(x-left) <= abs(x-right) else right for x in b]
    bins_boundary.append(new_bin)

print("Bin by Mean:", bins_mean)
print("Bin by Median:", bins_median)
print("Bin by Boundary:", bins_boundary)

# Flatten results
flatten_original = [x for b in bins for x in b]
flatten_mean = [x for b in bins_mean for x in b]
flatten_median = [x for b in bins_median for x in b]
flatten_boundary = [x for b in bins_boundary for x in b]

# Histograms
plt.figure(figsize=(10, 8))

plt.subplot(2,2,1)
plt.hist(flatten_original, bins=5, color='skyblue', edgecolor='black')
plt.title("Original Data Histogram")

plt.subplot(2,2,2)
plt.hist(flatten_mean, bins=5, color='orange', edgecolor='black')
plt.title("Bin by Mean Histogram")

plt.subplot(2,2,3)
plt.hist(flatten_median, bins=5, color='green', edgecolor='black')
plt.title("Bin by Median Histogram")

plt.subplot(2,2,4)
plt.hist(flatten_boundary, bins=5, color='red', edgecolor='black')
plt.title("Bin by Boundary Histogram")

plt.tight_layout()
plt.show()