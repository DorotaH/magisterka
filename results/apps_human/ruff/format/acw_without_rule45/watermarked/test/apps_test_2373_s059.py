N = int(input())
P = list(map(int, input().split()))

ls = N * [""]
cnt = 0

for i in range(N):
    ls[i] = "#" if P[i] == i + 1 else "."
if ls[-1] == "#":
    if ls[-2] == "#":
        ls[-1], ls[-2] = ".", "."
    else:
        ls[-1] = "."
    cnt += 1

for j in range(N - 1):
    if ls[j] == "#":
        if ls[1 + j] == "#":
            ls[1 + j] = "."
        cnt += 1

print(cnt)
