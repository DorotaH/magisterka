N = int(input())
P = list(map(int, input().split()))

ls = [""] * N
cnt = 0

for i in range(0, N):
    if not P[i] == i + 1:
        ls[i] = "."
    else:
        ls[i] = "#"

if ls[-1] == "#":
    if ls[-2] == "#":
        ls[-1], ls[-2] = ".", "."
    else:
        ls[-1] = "."
    cnt += 1

for j in range(0, N - 1):
    if ls[j] == "#":
        if ls[1 + j] == "#":
            ls[1 + j] = "."
        cnt += 1

print(cnt)
