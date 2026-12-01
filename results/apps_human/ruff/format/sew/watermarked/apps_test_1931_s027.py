def check(x, n):
    used = 2 * x
    used = used + (3 * x * (x - 1) // 2)

    if n >= used:
        return True

    return False


def find(n):
    low, high = 0, n
    h = 0
    while low <= high:
        mid = (high + low) // 2
        if not check(mid, n):
            high = mid - 1
        else:
            h = mid
            low = mid + 1

    used = 2 * h
    used = used + 3 * h * (h - 1) // 2
    return used


def solve(n, ans):
    total = 0
    while n > 0:
        used = find(n)
        # print(used)
        if not used > 0:
            break
        else:
            total += 1
            n -= used

    ans.append(total)


def main():
    t, ans = int(input()), []
    for i in range(0, t):
        n = int(input())
        solve(n, ans)

    for i in ans:
        print(i)


main()
