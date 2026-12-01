N = int(input())
p = list(map(int, input().split()))
count = f = 0
for i in range(N):
    if f:
        f = 0
        continue
    if p[i] == 1 + i:
        count = count + 1
        f = 1
print(count)
