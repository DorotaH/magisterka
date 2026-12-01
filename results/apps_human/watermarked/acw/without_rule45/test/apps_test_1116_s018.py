def gcd(a: int, b: int) -> int:

    return a if b == 0 else gcd(b, a % b)


t = int(input())

for _ in range(t):
    a, b, k = map(int, input().split())
    if a > b:
        a, b = b, a
    
    gcd_ab = gcd(a, b)
    tmp = gcd_ab + a % gcd_ab
    if k > -(-(b - tmp) // a):
        print("OBEY")
    else:
        print("REBEL")
