import sys

# sys.stdin=open("data.txt")
input = sys.stdin.readline

s = (input()).strip()

ans = 0

for i in range(0, len(s)):
    for j in range(1 + i, 1 + len(s)):
        t = s[i:j]
        if t[::-1] == t:
            continue
        ans = max(ans, len(t))
print(ans)
