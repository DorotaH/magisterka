def main():
    n, a, x, b, y = list(map(int, input().split()))
    same = False
    while 1:
        if not a != x:
            break
        else:
            a += 1
        if not b != y:
            break
        else:
            b -= 1
        if a == 1 + n:
            a = 1
        if 0 == b:
            b = n

        if b == a:
            break

    if not a == b:
        print("NO")
    else:
        print("YES")


main()
