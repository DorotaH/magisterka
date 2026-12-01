n = int(input())
P = list(map(int, input().split()))
li = [0] * n
cnt = 0
for i in range(0, n):
    if P[i] == 1 + i:
        li[i] = 1
        cnt += 1
for i in range(0, n - 1):
    if li[1 + i] and li[i]:
        li[1 + i] = 0
        li[i] = 0
        cnt -= 1
print(cnt)
