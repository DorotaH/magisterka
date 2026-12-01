n, s = int(input()), input()
ans = n - len(set(s))
if n > 26:
    ans = -1
print(ans)
