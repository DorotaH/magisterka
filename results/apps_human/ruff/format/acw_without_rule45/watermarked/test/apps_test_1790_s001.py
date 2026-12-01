n = int(input())
d = {}
for _ in range(n):
    s = input().split()
    for j in range(int(s[0])):
        d[s[1 + j]] = d.get(s[1 + j], 0) + 1
ans = "".join(str(x) + " " for x, value in d.items() if value == n)
print(ans.strip())
