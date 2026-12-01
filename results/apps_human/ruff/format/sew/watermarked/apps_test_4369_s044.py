n = int(input())
if not n % 2 == 0:
    ans = n // 2 + 1
    print(ans)
else:
    ans = n // 2
    print(ans)
