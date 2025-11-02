# Input dataset
dataset = list(map(int, input("Enter dataset values separated by space: ").split()))

# Number of clusters
k = int(input("Enter number of clusters: "))

# Check if k is valid
if k <= 0 or k > len(dataset):
    print("Invalid number of clusters. It should be between 1 and", len(dataset))
    exit()

# Print dataset
print("\nDataset:", dataset)
print("Number of clusters:", k)

# Input initial means
means = list(map(float, input(f"Enter {k} initial means separated by space: ").split()))

if len(means) != k:
    print(f"Error: You must enter exactly {k} initial means.")
    exit()

print("Initial means:", means)

# Function to assign clusters
def assign_clusters(data, means):
    clusters = [[] for _ in range(len(means))]
    for point in data:
        distances = [abs(point - m) for m in means]
        nearest_index = distances.index(min(distances))
        clusters[nearest_index].append(point)
    return clusters

# K-Means algorithm
step = 1
max_iterations = 100
tolerance = 1e-6

while step <= max_iterations:
    print(f"\nStep {step}:")
   
    # Assign clusters
    clusters = assign_clusters(dataset, means)
   
    # Print current clusters and means
    for i, cluster in enumerate(clusters):
        print(f"Cluster {i+1}: {cluster}, Mean: {means[i]:.4f}")

    # Calculate new means
    new_means = []
    for i, cluster in enumerate(clusters):
        if len(cluster) > 0:
            new_mean = sum(cluster) / len(cluster)
        else:
            new_mean = means[i]  # Keep the old mean if cluster is empty
            print(f"Warning: Cluster {i+1} is empty. Mean remains the same.")
        new_means.append(new_mean)

    # Check for convergence
    if all(abs(new - old) < tolerance for new, old in zip(new_means, means)):
        print("\nConvergence reached.")
        break

    means = new_means
    step += 1
else:
    print("\nMaximum iterations reached without full convergence.")

# Final clusters
print("\nFinal Clusters:")
for i, cluster in enumerate(clusters):
    print(f"Cluster {i+1}: {cluster}, Mean: {means[i]:.4f}")
