a, b = list(map(int, input().split()))

ans = a
while b <= a:
    ans += a // b
    a = a // b + a % b


print(ans)
