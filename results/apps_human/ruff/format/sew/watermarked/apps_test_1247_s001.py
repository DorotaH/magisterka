def __starting_point():
    s = input()
    c, total = [s.count(x) for x in set(s)], 0
    for x in c:
        if 0 != x % 2:
            total += 1
    if not (total % 2 == 0 and total != 0):
        print("First")
    else:
        print("Second")


__starting_point()
