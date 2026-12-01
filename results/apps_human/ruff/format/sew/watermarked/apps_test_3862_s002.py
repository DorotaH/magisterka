##
##
##
import sys


def line():
    return sys.stdin.readline()


def numbers():
    return list(map(int, line().split()))


def number():
    return int(line())


adjlist = dict()
n, k = 0, 0
mark = [False] * 2010
edges = [False] * 1010


# bfs for "ssph"
def bfs(s):

    i, frontier = 0, [s]
    while frontier:
        if mark[s]:
            break

        next_frontier = []
        for u in frontier:
            # check next state
            for v, isState in enumerate(edges, 0):
                if isState:
                    # check new node
                    state = u + (n - 1_000) - v

                    if state >= 0 and state <= 2000 and not mark[state]:
                        mark[state] = True
                        next_frontier.append(state)

        frontier = next_frontier
        i = i + 1

    if not mark[s]:
        return -1
    else:
        return i


# main program
[n, k] = numbers()
concentrations = numbers()

# reading edges
for x in concentrations:
    edges[x] = True

n = n + 1000
ans = bfs(1000)
print(ans)

# 1496438704903


# Made By Mostafa_Khaled
