A, B, K = list(map(int, input().split()))
ans = [a for a in range(1, 1 + A) if A % a == 0 and B % a == 0]
print((ans[-K]))
