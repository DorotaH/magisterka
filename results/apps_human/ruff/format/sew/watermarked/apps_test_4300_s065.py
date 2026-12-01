N = int(input())
D = list(map(int, input().split()))

ANS = 0
for i in range(0, N):
    for j in range(0, N):
        if i >= j:
            continue
        ANS = ANS + (D[i] * D[j])
print(ANS)
