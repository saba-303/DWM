from itertools import combinations
# --- INPUT SECTION ---
transactions = []
n = int(input("Enter number of transactions: "))

for i in range(n):
    items = input(f"Enter items for transaction {i+1} (space separated): ").strip().split(' ')
    transactions.append([item.strip() for item in items])

min_support = float(input("Enter minimum support (as decimal, e.g., 0.5 for 50%): "))
min_confidence = float(input("Enter minimum confidence (as decimal, e.g., 0.7 for 70%): "))

# --- APRIORI IMPLEMENTATION ---

# Function to calculate support of an itemset
def get_support(itemset):
    count = sum(1 for t in transactions if set(itemset).issubset(set(t)))
    return count / len(transactions)

# Get all unique items
items = sorted({item for t in transactions for item in t})
frequent_itemsets = []

print("\nFinding Frequent Itemsets...")
for k in range(1, len(items) + 1):
    candidates = list(combinations(items, k))
    current_frequent = [c for c in candidates if get_support(c) >= min_support]
    if not current_frequent:
        break
    frequent_itemsets.extend(current_frequent)
    print(f"Frequent {k}-itemsets:", current_frequent)

# Generate association rules
print("\nAssociation Rules (Support ≥", min_support, ", Confidence ≥", min_confidence, "):")
for itemset in frequent_itemsets:
    if len(itemset) > 1:
        for i in range(1, len(itemset)):
            for left in combinations(itemset, i):
                right = tuple(sorted(set(itemset) - set(left)))
                support = get_support(itemset)
                confidence = support / get_support(left)
                if confidence >= min_confidence:
                    print(f"{set(left)} -> {set(right)} | Support: {support*100:.2f}, Confidence: {confidence*100:.2f}")
