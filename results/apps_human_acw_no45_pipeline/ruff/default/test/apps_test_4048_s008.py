#!/usr/bin/env python3
def main():
    N = int(input())

    candidate = [
        (divisor, N // divisor)
        for divisor in range(1, 1 + int(N**0.5))
        if N % divisor == 0
    ]
    ans = min(a + b - 2 for a, b in candidate)
    print(ans)


def __starting_point():
    main()


__starting_point()
