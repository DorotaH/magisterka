s = sum(list(map(int, input().split())))
ans = 'bust' if 21 < s else 'win'
print(ans)
