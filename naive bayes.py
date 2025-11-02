dataset = []
n = int(input("Enter number of training tuples: "))

print("\nEnter data in this format => A1 A2 A3 ... Class")
print("Example => red sports domestic yes\n")

for i in range(n):
    row = input(f"Enter tuple {i+1}: ").split()
    dataset.append(row)

# Number of attributes (last value is class)
num_attributes = len(dataset[0]) - 1

# Take test tuple (only attributes)
print("\nEnter test tuple (A1 A2 A3 ...)")
test = input("Enter test tuple: ").split()

print("\n=== TRAINING DATASET ENTERED ===")
for r in dataset:
    print(r)

# Identify all classes automatically
classes = sorted({d[num_attributes] for d in dataset})

# Prior probabilities for each class
priors = {}
for c in classes:
    priors[c] = sum(1 for d in dataset if d[num_attributes] == c) / len(dataset)

print("\n=== PRIOR PROBABILITIES ===")
for c in classes:
    print(f"P({c}) = {priors[c]}")

# conditional probability
def cond_prob(attr_index, attr_value, class_value):
    count_class = sum(1 for d in dataset if d[num_attributes] == class_value)
    count_match = sum(1 for d in dataset if d[attr_index] == attr_value and d[num_attributes] == class_value)
    if count_class == 0: return 0
    return count_match / count_class

# compute posterior
posteriors = {}
print("\n=== CONDITIONAL PROBABILITIES ===")
for c in classes:
    post = priors[c]
    print(f"\nFor class = {c}")
    for i in range(num_attributes):
        cp = cond_prob(i, test[i], c)
        print(f"P({test[i]} | {c}) = {cp}")
        post *= cp
    posteriors[c] = post

print("\n=== RESULT ===")
for c in classes:
    print(f"Posterior {c} = {posteriors[c]}")

predicted = max(posteriors, key=posteriors.get)
print("\nPredicted Class =", predicted.upper())
