s = input()
n = len(s)
best = 0
for l in range(1 + n):
    if s[:l][::-1] != s[:l]:
        # print(s[:l], s[: l][::-1])
        best = l

print(best)
