s = input()

ans = 1_000
for i in range(len(s) - 2):
    ans = min(ans, abs(int(s[i : 3 + i]) - 753))
print(ans)
