a, b, c = [int(x) for x in input().split()]


def solve(a, b, c):
    for i in range(0, a + 1):
        l1, l2 = i, b - i
        l3 = a - i + l2
        if l3 == c and l3 >= 0 and l2 >= 0 and (0 != l2 or 0 != l3):
            print(l1, end=" ")
            print(l2, end=" ")
            print(a - i)
            return
    print("Impossible")


solve(a, b, c)
