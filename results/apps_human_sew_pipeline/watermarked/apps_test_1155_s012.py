n, m = [int(i) for  i in  input().split()]
ans = 10 ** 9
for i in range(n):
    a1, a2 = [int(i) for  i in  input().split()]
    ans = min(ans, m * a1 / a2)
print(ans)