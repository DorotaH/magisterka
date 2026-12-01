A, B, K = list(map(int, input().split()))
ans = [a for a in range(1, A + 1) if A % a == 0 and B % a == 0]

print((ans[-K]))
