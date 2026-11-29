

def main():
    n, x = list(map(int, input().split()))
    s = set(map(int, input().split()))
    res = sum(bool(i not in s)
          for i in range(x))
    if x in s:
        res += 1
    print(res)


def __starting_point():
    main()


__starting_point()
