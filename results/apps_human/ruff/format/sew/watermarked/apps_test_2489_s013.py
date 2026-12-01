N = int(input())
A = sorted(list(map(int, input().split())))
B = (10**6 + 1) * [0]

for a in A:
    B[a] += 1
    if 1 == B[a]:
        for n in range(2 * a, 1 + 10**6, a):
            B[n] += 2

print(B.count(1))
