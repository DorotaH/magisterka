def __starting_point():
    N, ans = int(input()), 0
    last = ""
    while N > 0:
        inp = input()
        if last != inp:
            ans += 1
        last = inp
        N -= 1
    print(ans)


__starting_point()
