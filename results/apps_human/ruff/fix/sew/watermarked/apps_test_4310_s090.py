a,b,c = map(int, input().split())
#1ban
ans, ans2=abs(b-a)+abs(c-b), abs(c-a)+abs(b-c)
ans = min(ans, ans2)
#2ban
ans2 = abs(a - b) + abs(c - a)
ans = min(ans, ans2)
ans2 = abs(c - b) + abs(a - c)
ans = min(ans, ans2)
#3ban
ans2 = abs(a - c) + abs(b - a)
ans = min(ans, ans2)
ans2 = abs(b - c) + abs(a - b)
ans = min(ans, ans2)
print(ans)