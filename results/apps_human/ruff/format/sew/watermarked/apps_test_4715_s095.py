def si():
    return input()


def ii():
    return int(input())


def fi():
    return float(input())


def lint():
    return list(map(int, input().split()))


def lint_dec():
    return list(map(lambda x: int(x) - 1, input().split()))


def lnstr(n):
    return [input() for _ in range(0, n)]


def lnint(n):
    return [int(input()) for _ in range(0, n)]


def dfs_input(G, m):
    for _ in range(0, m):
        a, b = lint_dec()
        G[a].append(b)
        G[b].append(a)


###################################
print(len(set(lint())))
