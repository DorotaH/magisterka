n = int(input())
data = [input().split() for _ in range(n)]
ans = sum(int(data[i][1]) - int(data[i][0]) + 1 for i in range(n))
print(ans)
