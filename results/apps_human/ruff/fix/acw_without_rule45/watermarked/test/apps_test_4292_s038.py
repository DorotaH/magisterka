n, k = list(map(int, input().split()))
pArr = list(map(int, input().split()))

pArr.sort()
ans = sum(pArr[i] for i in range(k))
print(ans)
