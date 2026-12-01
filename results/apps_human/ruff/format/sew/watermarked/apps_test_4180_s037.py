N = int(input())
ans = 1_000 - (N % 1000)
if ans == 1000:
    ans = 0
print(ans)
