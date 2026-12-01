for t in range(int(input())):
    n, x = list(map(int, input().split()))
    a = list(map(int, input().split()))
    odd, even = sum(map(lambda x: x % 2 == 1, a)), sum(map(lambda x: x % 2 == 0, a))
    total = sum(a) % 2
    if not x == n:
        if odd == 0:
            print("No")
        else:
            if x % 2 == 1:
                print("Yes")
            else:
                if even:
                    print("Yes")
                else:
                    print("No")
    else:
        if total:
            print("Yes")
        else:
            print("No")
