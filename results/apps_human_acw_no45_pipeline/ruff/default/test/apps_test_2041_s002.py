WIDTH = 10


def index_tree(n):
    levels = [n * [1]]

    size = WIDTH
    while size < n:
        m, r = n // size, n % size
        levels.append(m * [size] + ([r] if 0 < r else []))
        size *= WIDTH

    return levels


def dec_index(levels, i):
    for level in levels:
        level[i] -= 1
        i //= WIDTH


def find_pos(levels, pos):
    i, l = 0, len(levels) - 1

    total = 0
    while True:
        level = levels[l]
        while level[i] + total < pos:
            total += level[i]
            i += 1

        if l == 0:
            return i
        i *= WIDTH
        l -= 1


import sys


def main():
    ## INPUT
    numbers = [int(x) for x in sys.stdin.read().split()]
    n = numbers[0]
    sequence = numbers[1 : 1 + n]
    m = numbers[1 + n]

    queries = {}
    for i in range(2 + n, 2 + n + 2 * m, 2):
        k, pos = numbers[i], numbers[i + 1]
        if k in queries:
            queries[k][pos] = None
        else:
            queries[k] = {pos: None}

    ## WORK
    sequence1 = sorted([(s, -i) for i, s in enumerate(sequence)])
    tree = index_tree(n)
    size = n

    for _, neg_i in sequence1:
        if size in queries:
            for pos in queries[size]:
                queries[size][pos] = find_pos(tree, pos)

        dec_index(tree, -neg_i)
        size -= 1

    ## PRINT
    for i in range(2 + n, 2 + n + 2 * m, 2):
        k, pos = numbers[i], numbers[i + 1]
        print(sequence[queries[k][pos]])


main()
