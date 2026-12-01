a, b = map(int, input().split())
ans = 0
while b <= a:
    ans += a - a % b
    a = a // b + a % b
print(ans + a)
