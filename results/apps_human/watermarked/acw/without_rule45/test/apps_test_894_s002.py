def Abs(a):
    return -a if a < 0 else a


def main():
    x, y = [int(a) for a in input().split(' ')]
    val = Abs(y) + Abs(x)
    if (0 > x and y > 0):
        print(-val, '0', '0', val)
    if (0 > x and y < 0):
        print(-val, '0', '0', -val)
    if (0 < x and y > 0):
        print('0', val, val, '0')
    if (0 < x and y < 0):
        print('0', -val, val, '0')
        

main()
