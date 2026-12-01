s, players = input(), ["First", "Second"]

if s[0] == s[-1]:
    last = 1
else:
    last = 0
cnt = (len(s) - 2 + 1 + last) % 2
ans = players[cnt]

print(ans)
