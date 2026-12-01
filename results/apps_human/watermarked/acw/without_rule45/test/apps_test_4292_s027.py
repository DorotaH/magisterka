n, k = list(map(int, input().split()))
p = list(map(int, input().split()))
p.sort(reverse=False)
ans = sum(p[i] for i in range(k))
print(ans)


