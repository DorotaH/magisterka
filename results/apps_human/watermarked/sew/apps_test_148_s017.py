def main():
    n, a, x, b, y = map(int, input().split())
    a = a - 1
    x = x - 1
    b = b - 1
    y = y - 1
    if  a > x:
        x += n
    if  y > b:
        b += n
    while  a != x and  b != y:
        a = a + 1
        b = b - 1
        if a % n == b % n:
            print("YES")
            return 0
    print("NO")
    return  0

main()
