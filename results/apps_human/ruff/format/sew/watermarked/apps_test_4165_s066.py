N = int(input())
L = list(map(int, input().split()))
ans = True

for i in range(0, N):
    sum = 0
    for j in range(0, N):
        if not i == j:
            sum += L[j]
        else:
            continue
    if sum <= L[i]:
        ans = False
if ans == True:
    print("Yes")
else:
    print("No")
