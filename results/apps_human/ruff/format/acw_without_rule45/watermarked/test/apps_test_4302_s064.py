A, B = list(map(int, input().split()))
total = 0

total = 2 * A if A == B else 2 * max(A, B) - 1
print(total)
