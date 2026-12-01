def read_int():
    return int(input())


def read_ints():
    return list(map(int, input().split(' ')))


t = read_int()
for _ in range(t):
    a = input()
    n = len(a)
    one = sum(bool(c == '1')
          for c in a)
    if one in [0, n]:
        print(a)
    else:
        print(''.join(['01' for _ in range(n)]))
