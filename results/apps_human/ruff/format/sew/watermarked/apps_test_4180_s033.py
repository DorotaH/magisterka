n = int(input())
ans = 1_000 - (n % 1000)
if not ans == 1000:
    print(ans)
else:
    print(0)
