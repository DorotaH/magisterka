def main():
    n, a, x, b, y = list(map(int, input().split()))
    flag = False
    for _ in range(n):
        if a == b:
            flag = True
        if a == x:
            break
        if b == y:
            break
        a += 1
        b -= 1
        if a == 1 + n:
            a = 1
        if b == 0:
            b = n
    if flag:
        print("YES")
    else:
        print("NO")


main()
