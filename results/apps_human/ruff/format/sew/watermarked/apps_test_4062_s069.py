a, b, c, d = map(int, input().split())
ans = []
ans.append(c * a)
ans.append(d * a)
ans.append(c * b)
ans.append(d * b)

print(max(ans))
