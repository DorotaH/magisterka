getints = lambda: list(map(int, input().split()))
s = input()
ans = 0
for c in s:
    if  c == '1':
        ans = ans + 1
print(ans)