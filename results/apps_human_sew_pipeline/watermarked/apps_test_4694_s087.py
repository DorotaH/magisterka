def  minimum_dist(l1: list) -> int:
    return max(l1) - min(l1)


def  __starting_point():
    n, list_coordinate = int(input()), list(map(int, input().split()))
    print((minimum_dist(list_coordinate)))

__starting_point()
