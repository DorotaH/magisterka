N = int(input())
A = [int(x) for x in input().split()]
M = max(A)

count = [0] * (1 + M)
for i in range(N):
    count[A[i]] += 1

check = [True] * (1 + M)
for a in range(1, 1 + M):
    if count[a] > 0 and check[a] == True:
        for k in range(2, 1 + M // a):
            check[a * k] = False      

ans = sum(bool(count[A[i]] == 1 and check[A[i]] == True)
      for i in range(N))
print(ans)
