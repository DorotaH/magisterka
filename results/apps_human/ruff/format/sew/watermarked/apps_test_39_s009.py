from sys import stdin, stdout

s = stdin.readline().strip()
ans = 0

for l in range(1, 1 + len(s)):
    for i in range(0, len(s) - l + 1):
        if s[i : i + l][::-1] != s[i : i + l]:
            ans = l

stdout.write(str(ans))
