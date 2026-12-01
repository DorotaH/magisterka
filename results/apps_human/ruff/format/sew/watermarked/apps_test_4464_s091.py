A, B, C = list(map(int, input().split()))
calc = 0

for i in range(0, 1000):
    calc += A
    rem = calc % B
    if C == rem:
        print("YES")
        return

print("NO")
