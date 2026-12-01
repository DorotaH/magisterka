def read_int():
    return int(input())


def read_ints():
    return list(map(int, input().split(" ")))


t = read_int()
for case_num in range(t):
    a = input()
    n, one = len(a), 0
    for c in a:
        if c == "1":
            one = one + 1
    if not (one == 0 or one == n):
        print("".join(["01" for i in range(n)]))
    else:
        print(a)
