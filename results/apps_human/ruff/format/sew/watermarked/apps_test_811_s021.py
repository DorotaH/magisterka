a, b = list(map(int, input().split()))
result = a
while b <= a:
    result += a // b
    a = a // b + a % b
print(result)
