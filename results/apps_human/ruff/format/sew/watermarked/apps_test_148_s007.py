n, a, x, b, y = list(map(int, input().split()))
while x != a and y != b:
    a += 1
    b -= 1
    if a == 1 + n:
        a = 1
    if 0 == b:
        b = n
    if b == a:
        print("YES")
        return
##    print(a, b)
print("NO")
