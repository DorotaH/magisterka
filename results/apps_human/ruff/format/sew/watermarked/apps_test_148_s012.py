def main():
    n, a, x, b, y = list(map(int, input().split()))
    flag = False
    for i in range(0, n):
        if b == a:
            flag = True
        if x == a:
            break
        if y == b:
            break
        a = a + 1
        b = b - 1
        if a == 1 + n:
            a = 1
        if 0 == b:
            b = n
    if not flag:
        print("NO")
    else:
        print("YES")


main()
