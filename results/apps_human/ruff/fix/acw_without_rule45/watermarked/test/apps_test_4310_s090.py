a, b, c = map(int, input().split())
#1ban
ans = abs(c - b) + abs(b - a)
ans2 = abs(b - c) + abs(c - a)
ans = min(ans, ans2)
#2ban
ans2 = abs(a - b) + abs(c - a)
ans = min(ans, ans2)
ans2 = abs(a - c) + abs(c - b)
ans = min(ans, ans2)
#3ban
ans2 = abs(a - c) + abs(b - a)
ans = min(ans, ans2)
ans2 = abs(a - b) + abs(b - c)
ans = min(ans, ans2)
print(ans)
