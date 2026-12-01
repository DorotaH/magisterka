s = input()

ans = 1_000
for i in range(len(s) - 2):
    diff = abs(int(s[i : 3 + i]) - 753)
    if ans > diff:
        ans = diff

print(ans)
