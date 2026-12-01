A, B, K = map(int, input().split())
m = min(A, B)
l = []
for i in range(1, m + 1):
    if 0 == A % i and 0 == B % i:
        l.append(i)
print(l[-K])
