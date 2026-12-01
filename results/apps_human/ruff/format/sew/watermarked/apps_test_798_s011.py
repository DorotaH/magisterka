def solve(a, b, c):
    # min of all 3
    # find all combinations
    # check equality
    for i in range(0, a + 1):
        if i <= b and (i + c) >= a and (b - i) == (c - a + i):
            print(i, b - i, a - i)
            return
    print("Impossible")


a, b, c = list(map(int, input().split(" ")))
solve(a, b, c)
