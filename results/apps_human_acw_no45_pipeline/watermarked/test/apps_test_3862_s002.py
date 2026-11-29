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


adjlist = {}
n, k = 0, 0
mark = [False] * 2010
edges = [False] * 1010

# bfs for "ssph"


def bfs(s):
    
    i = 0
    frontier = [s]
    while frontier:

        if mark[s]:
            break ;

        next_frontier = []
        for u in frontier:

            # check next state
            for v, isState in enumerate(edges):
                if isState:
                    # check new node
                    state = (n - 1000) + u - v

                    if 0 <= state and 2000 >= state and not mark[state]:
                        mark[state] = True
                        next_frontier.append(state)

        frontier = next_frontier
        i += 1

    return i if mark[s] else -1


# main program
[n, k] = numbers()
concentrations = numbers()

# reading edges
for x in concentrations:
    edges[x] = True

n = 1000 + n
ans = bfs(1000)
print(ans)

# 1496438704903




# Made By Mostafa_Khaled
