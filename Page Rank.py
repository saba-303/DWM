n = int(input("Enter number of nodes: "))
print("Enter adjacency matrix:")
matrix = [list(map(int, input().split())) for _ in range(n)]

d = float(input("Enter damping factor (example 0.85): "))
iterations = int(input("Enter number of iterations: "))

pr = [1/n] * n   # initial rank

for it in range(iterations + 1):

    print(f"\nIteration: {it}")
    for i in range(n):
        print(f"Node {i}: {pr[i]:.6f}")

    if it == iterations:       # stop after printing last iteration
        break

    new_pr = [(1 - d) / n] * n  # base value

    # distribute rank
    for j in range(n):
        outdeg = sum(matrix[j])
        if outdeg > 0:
            share = pr[j] / outdeg
            for i in range(n):
                if matrix[j][i] == 1:
                    new_pr[i] += d * share

    pr = new_pr                 # update

max_rank = max(pr)
max_page = pr.index(max_rank)

print("\nFINAL PAGE RANKS:", pr)
print(f"Page with maximum rank = Node {max_page}  with rank = {max_rank:.6f}")











