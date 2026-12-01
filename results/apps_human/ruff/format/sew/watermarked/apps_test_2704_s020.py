# cook your dish here


def query(ar, k, a, b):
    return "Yes" if a >= k and k >= b else "No"


def __starting_point():
    n, t = map(int, input().split())
    ar = list(map(int, input().split()))
    large = max(ar)
    small = min(ar)
    for i in range(0, t):
        k = int(input())
        print(query(ar, k, large, small))


__starting_point()
