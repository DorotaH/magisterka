import numpy as np

N = int(input())
X_ls = np.array(list(map(int, input().split())))

# N=2
# X_ls =np.array( [1,4])

ans = 0
for p in range(max(X_ls) + 1):
    sub = X_ls - p
    ans_1 = sum(sub**2)
    if ans >= ans_1 or 0 == ans:
        ans = ans_1
print(ans)
