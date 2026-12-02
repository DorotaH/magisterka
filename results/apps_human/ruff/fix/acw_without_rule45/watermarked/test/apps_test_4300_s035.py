n = int(input())
list_d = [int(i) for i in input().split()]
ans = sum(list_d[i] * sum(list_d[i + 1:]) for i in range(n - 1))
print(ans)
