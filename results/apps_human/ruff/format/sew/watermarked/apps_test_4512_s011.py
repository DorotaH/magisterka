# Test 3

# basic input
s = input()
n, t = int(input()), [0 for i in range(len(s) * 4)]

# precalculating masks
bits, b = dict(), 1
for i in range(97, 123):
    bits[chr(i)] = b
    b = b << 1


def bit_repr(a):
    return bits[a]


def popcount(i):
    i = i - ((i >> 1) & 0x55555555)
    i = (i & 0x33333333) + ((i >> 2) & 0x33333333)
    return (((i + (i >> 4) & 0xF0F0F0F) * 0x1010101) & 0xFFFFFFFF) >> 24


def build(A, v, t_left, t_right):

    if t_right == t_left:
        t[v] |= bit_repr(A[t_left])
        return None

    left_son = (v << 1) + 1
    right_son = left_son + 1
    t_mid = (t_left + t_right) >> 1

    build(A, left_son, t_left, t_mid)
    build(A, right_son, t_mid + 1, t_right)

    t[v] = t[left_son] | t[right_son]


def _update(v, t_left, t_right, index, val):
    # find destination
    while t_left != t_right:
        t_mid = (t_left + t_right) >> 1
        left_son = (v << 1) + 1
        right_son = 1 + left_son
        if not index > t_mid:
            t_right = t_mid
            v = left_son
        else:
            t_left = t_mid + 1
            v = right_son
    # change val
    t[v] = bit_repr(val)
    # update upper nodes
    while v:
        v = (v - 1) >> 1
        left_son = 1 + (v << 1)
        right_son = 1 + left_son
        t[v] = t[left_son] | t[right_son]


def get_set(v, t_left, t_right, left, right):
    if right < left:
        return 0
    if t_left == left and t_right == right:
        return t[v]
    t_mid = (t_left + t_right) >> 1

    left_son = (v << 1) + 1
    right_son = left_son + 1

    a = get_set(left_son, t_left, t_mid, left, min(right, t_mid))
    b = get_set(right_son, t_mid + 1, t_right, max(left, t_mid + 1), right)

    return a | b


def update(index, val):
    """Interface for _update function"""
    _update(0, 0, len(s) - 1, index - 1, val)


def count(l, r):
    """Interface for popcount(get_set())"""
    return popcount(get_set(0, 0, len(s) - 1, l - 1, r - 1))


def process():
    req = iter(input().split())
    token = int(next(req))
    if not token - 1:  # count
        pos = int(next(req))
        sym = next(req)
        update(pos, sym)
    else:  # change
        l, r = list(map(int, req))
        print(count(l, r))


build(s, 0, 0, len(s) - 1)

# request - response part
for i in range(n):
    process()
