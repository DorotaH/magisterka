def answer(a: int, b: int, c: int, k: int) -> int:
    nums = sorted((a, b, c))
    nums[-1] = nums[-1] * (2**k)

    return sum(nums, 0)


def main():
    a, b, c = list(map(int, input().split()))
    k = int(input())
    print((answer(a, b, c, k)))


def __starting_point():
    main()


__starting_point()
