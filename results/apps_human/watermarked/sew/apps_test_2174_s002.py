n, s = int(input()), list(map(int, input().split()))
s.sort()
ans = sum([abs((i + 1) - s[i]) for i in range(n)], 0)
print (ans)