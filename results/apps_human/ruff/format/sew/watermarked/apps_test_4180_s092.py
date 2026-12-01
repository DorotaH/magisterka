N = int(input())
ans = 1_000 - (N % 1000)
if not ans == 1000:
    print(ans)
else:
    print(0)
