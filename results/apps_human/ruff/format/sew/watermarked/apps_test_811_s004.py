a, b = list(map(int, input().split()))
out = a
while b <= a:
    out += a // b
    a = a // b + a % b
print(out)
