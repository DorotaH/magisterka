n = int(input())
s = input()


def sw(sl, dp):
    for i in range(1, n - 1):
        if sl[i] == "o" and dp[i] == "S":
            dp[i + 1] = dp[i - 1]
        elif sl[i] == "o" and dp[i] == "W":
            dp[i + 1] = "W" if dp[i - 1] == "S" else "S"
        elif sl[i] == "x" and dp[i] == "S":
            dp[i + 1] = "W" if dp[i - 1] == "S" else "S"
        else:
            dp[i + 1] = dp[i - 1]


sl = list(s)
dp = [0] * n
dp[0] = "S"
dp[1] = "S"
sw(sl, dp)
if sl[0] == "o":
    if (
        dp[n - 1] != "W"
        and sl[n - 1] == "x"
        and dp[n - 2] == "S"
        or dp[n - 1] != "W"
        and sl[n - 1] != "x"
        and sl[n - 1] == "o"
        and dp[n - 2] != "S"
        or dp[n - 1] == "W"
    ):
        pass
    elif sl[n - 1] == "x" or sl[n - 1] == "o":
        res = "".join(dp)
        print(res)
        return
else:
    if (
        dp[n - 1] != "S"
        and sl[n - 1] == "x"
        and dp[n - 2] == "W"
        or dp[n - 1] != "S"
        and sl[n - 1] != "x"
        and sl[n - 1] == "o"
        and dp[n - 2] != "W"
        or dp[n - 1] == "S"
    ):
        pass
    elif sl[n - 1] == "x" or sl[n - 1] == "o":
        res = "".join(dp)
        print(res)
        return
dp = [0] * n
dp[0] = "S"
dp[1] = "W"
sw(sl, dp)
if sl[0] == "o":
    if (
        dp[n - 1] != "S"
        and sl[n - 1] == "x"
        and dp[n - 2] == "W"
        or dp[n - 1] != "S"
        and sl[n - 1] != "x"
        and sl[n - 1] == "o"
        and dp[n - 2] != "W"
        or dp[n - 1] == "S"
    ):
        pass
    elif (
        dp[n - 1] != "S"
        and sl[n - 1] == "x"
        and dp[n - 2] != "W"
        or dp[n - 1] != "S"
        and sl[n - 1] != "x"
        and sl[n - 1] == "o"
        and dp[n - 2] == "W"
    ):
        res = "".join(dp)
        print(res)
        return
else:
    if dp[n - 1] == "W":
        pass
    elif sl[n - 1] == "x":
        if dp[n - 2] == "S":
            pass
        else:
            res = "".join(dp)
            print(res)
            return
    elif sl[n - 1] == "o":
        if dp[n - 2] == "S":
            res = "".join(dp)
            print(res)
            return
        else:
            pass

dp = [0] * n
dp[0] = "W"
dp[1] = "S"
sw(sl, dp)
if sl[0] == "o":
    if dp[n - 1] == "S":
        pass
    elif sl[n - 1] == "x":
        if dp[n - 2] == "S":
            pass
        else:
            res = "".join(dp)
            print(res)
            return
    elif sl[n - 1] == "o":
        if dp[n - 2] == "S":
            res = "".join(dp)
            print(res)
            return
        else:
            pass
else:
    if dp[n - 1] == "W":
        pass
    elif sl[n - 1] == "x":
        if dp[n - 2] == "W":
            pass
        else:
            res = "".join(dp)
            print(res)
            return
    elif sl[n - 1] == "o":
        if dp[n - 2] == "W":
            res = "".join(dp)
            print(res)
            return
        else:
            pass

dp = [0] * n
dp[0] = "W"
dp[1] = "W"
sw(sl, dp)
if sl[0] == "o":
    if dp[n - 1] == "W":
        pass
    elif sl[n - 1] == "x":
        if dp[n - 2] == "W":
            pass
        else:
            res = "".join(dp)
            print(res)
            return
    elif sl[n - 1] == "o":
        if dp[n - 2] == "W":
            res = "".join(dp)
            print(res)
            return
        else:
            pass
else:
    if dp[n - 1] == "S":
        pass
    elif sl[n - 1] == "x":
        if dp[n - 2] == "S":
            pass
        else:
            res = "".join(dp)
            print(res)
            return
    elif sl[n - 1] == "o":
        if dp[n - 2] == "S":
            res = "".join(dp)
            print(res)
            return
        else:
            pass

print(-1)
