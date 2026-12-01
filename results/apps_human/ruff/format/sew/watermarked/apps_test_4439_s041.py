A, B = int(input()), int(input())
lis = [1, 2, 3]
x, y = lis.index(A), lis.index(B)
lis[x] = 0
lis[y] = 0
ans = sum(lis, 0)
print(ans)
