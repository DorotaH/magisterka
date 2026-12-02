n = int(input())
s = input()
if (n > 26):
    print(-1)
else:
    d = dict()
    for i in range(len(s)):
        d[s[i]] = d.get(s[i], 0) + 1
    ans = sum(value - 1 for i, value in d.items())
    print(ans)
