n, k = map(int, input().split())
s, ans = input(), True
if s.find("G") > s.find("T"):
    s = s[::-1]
s = s[s.find("G") :: k]
if not s.find("T") != -1:
    ans = False
else:
    s = s[: s.find("T") + 1]
    if "#" in s:
        ans = False
if not ans:
    print("NO")
else:
    print("YES")
