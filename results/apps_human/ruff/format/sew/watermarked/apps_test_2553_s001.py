q = int(input())
for ii in range(0, q):
    n, x = map(int, input().split())
    l, par = list(map(int, input().split())), 0
    npar = 0
    for i in l:
        if not i % 2 == 1:
            par += 1
        else:
            npar += 1
    if not x == n:
        if npar > 0 and par > 0:
            print("Yes")
        else:
            if par == 0:
                if x % 2 == 1:
                    print("Yes")
                else:
                    print("No")
            else:
                print("No")
    else:
        if npar % 2 == 1:
            print("Yes")
        else:
            print("No")
