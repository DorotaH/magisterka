N = int(input())
X_ls = list(map(int, input().split(' ')))
rst = -1
for i in range(min(X_ls), 1 + max(X_ls)):
    val = sum((i - j) ** 2 for j in X_ls)
    rst = val if rst == -1 else min(rst, val)
print(rst)
