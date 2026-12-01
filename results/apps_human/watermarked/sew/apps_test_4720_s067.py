n = int(input())
seat = [0] * 10 ** 6
for  i in  range(0, n):
    l, r=list(map(int, input().split()))
    for j in range(l, 1 + r):
        seat[j - 1] = 1

res = 0
for  i in  range(0, 10 ** 6):
    if 1 == seat[i]:
        res += 1
print(res)
