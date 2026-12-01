n, k = map(int, input().split())

ans = k // n
if k % n:
    ans = ans + 1
print(ans)
