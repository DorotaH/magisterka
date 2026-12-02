import sys

input=sys.stdin.readline

def  main():
    n, m, d=[int(x) for  x in  input().split()]
    C=[int(x) for  x in  input().split()]

    current = -1
    ans = [0] * (1000 * 1000)
    for i, c in enumerate(C, 0):
        current+=d-1
        for j in range(c):
            current = current + 1
            ans[current]=1 + i

    if not current + d < n:
        print("YES")
        amari = current - (n - 1)
        count = 0
        for a in ans:
            if a == 0 and amari > 0:
                amari -= 1
                continue
            count += 1
            print(a, end=" ")
            if count == n:
                break
        print("")
    else:
        print("NO")









def  __starting_point():
    main()



__starting_point()
