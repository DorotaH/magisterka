s = sum(list(map(int, input().split())), 0)
if s > 21:
    ans = "bust"
else:
    ans = "win"
print(ans)
