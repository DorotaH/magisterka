n = int(input())
s = input()
ans = n - len(set(s))
if 26 < n:
    ans = -1
print(ans)
