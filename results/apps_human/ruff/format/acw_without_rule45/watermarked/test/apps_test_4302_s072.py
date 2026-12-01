A, B = list(map(int, input().split()))

print((B + A if A == B else 2 * max(A, B) - 1))
