def magicOne(longest):
    count = 0
    for side2 in range (2, 1 + longest):
        other = longest ^ side2
        if other <= side2 and other + side2 > longest:
            count += 1
    return count


def magicXor(n):
    return sum(magicOne(i) for i in range(1, 1 + n))


def test():
    print(magicXor(6) == 1)
    print(magicXor(10) == 2)


def ni():
    s = input()
    while len(s) == 0:
        s = input()
    try:
        return int(s)
    except:
        return 0


print(magicXor(ni()))
