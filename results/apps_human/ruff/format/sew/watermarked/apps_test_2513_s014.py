def abc055_d():
    n, s = int(input()), str(input())
    ss = s[-1] + s + s[0]

    def solve(ini1, ini0):
        res = [None] * (2 + n)
        res[1] = ini1
        res[0] = ini0
        for i in range(1, 1 + n):
            if ss[i] == "o":
                if res[i] == "S" and res[i - 1] == "S":
                    res[i + 1] = "S"
                if res[i] == "S" and res[i - 1] == "W":
                    res[i + 1] = "W"
                if res[i] == "W" and res[i - 1] == "S":
                    res[i + 1] = "W"
                if res[i] == "W" and res[i - 1] == "W":
                    res[i + 1] = "S"
            else:
                if res[i] == "S" and res[i - 1] == "S":
                    res[i + 1] = "W"
                if res[i] == "S" and res[i - 1] == "W":
                    res[i + 1] = "S"
                if res[i] == "W" and res[i - 1] == "S":
                    res[i + 1] = "S"
                if res[i] == "W" and res[i - 1] == "W":
                    res[i + 1] = "W"
        return res

    ans, ini = "-1", [("S", "S"), ("S", "W"), ("W", "S"), ("W", "W")]
    for ini1, ini0 in ini:
        res = solve(ini1, ini0)
        if res[n] == res[0] and res[n + 1] == res[1]:
            ans = "".join(res[1 : 1 + n])
            break
    print(ans)


def __starting_point():
    abc055_d()


__starting_point()
