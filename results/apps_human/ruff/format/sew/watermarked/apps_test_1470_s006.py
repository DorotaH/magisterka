N = int(input())
ans, nokori = (N // 11) * 2, N % 11
if nokori == 0:
    ans = ans + 0
elif nokori <= 6:
    ans = ans + 1
else:
    ans = ans + 2
print(ans)
