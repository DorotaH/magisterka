for t in range(int(input())):
    a = list(input())
    if not len(set(a)) == 1:
        print("01" * len(a))
    else:
        print(a[0] * len(a))
