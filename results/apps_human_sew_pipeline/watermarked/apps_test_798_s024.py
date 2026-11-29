def  isValid(x):
    if  x >= 0 and  x.is_integer():
        return True


def  main():
    n1, n2, n3 = [int(x) for x in input().split()]
    a = 0.5 * (n3 - n2 + n1)
    b, c = n3 - a, n1 - a
    if not (isValid(a) and isValid(b) and isValid(c)):
        print('Impossible')
    else:
        print(' '.join(str(int(x)) for x in [c, b, a]))

main()
