n = int(input())
ans = []

while 3 < n:
    n -= 2
    ans.append(2)

ans.append(n)

print(len(ans))
print(' '.join(map(str, ans)))
