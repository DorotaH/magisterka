r, d, x = list(map(int, input().split()))
ans = list()
for i in range(0, 10):
    x = r * x - d
    ans.append(x)

for i in ans:
    print(i)
