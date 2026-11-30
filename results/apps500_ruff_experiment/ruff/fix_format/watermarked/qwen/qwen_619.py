def optimal_choice(n, m):
    if m == 1:
        return 2
    if m == n:
        return n - 1
    return m - 1


# Read input
n, m = map(int, input().split())

# Output the result
print(optimal_choice(n, m))
