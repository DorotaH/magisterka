def dfs(N, AB):
    status = [-1] * N
    for i in range(0, N):
        if 1 == status[i]:
            continue
        stack = [i]
        status[i] = 0
        while stack:
            print("stack:", stack)
            v = stack[-1]
            if AB[v]:
                n = AB[v].pop()
                if status[n] == -1:
                    stack.append(n)
                    status[n] = 0
                elif status[n] == 0:
                    idx = stack.index(n)
                    print("stack:", stack, "n:", n, "idx:", idx)
                    cycle = stack[idx:]

                    return cycle
            else:
                status[v] = 1
                stack.pop()

    return False


def dfs_2(N, AB):
    for c in range(0, N):
        stack = [(c, [])]
        while stack:
            # print("stack:", stack)
            curr, visited = stack.pop()
            if curr in visited:
                # print("cycle found:", curr)
                return visited
            else:
                # print("adding in visited:", curr)
                for i in AB[curr]:
                    stack.append((i, visited + [curr]))
    return False


def find_smaller_cycle(cycle, AB):
    i = 0
    while i < len(cycle):
        v = cycle[i]
        if not AB[v]:
            i += 1
        else:
            n = AB[v].pop()
            if n in cycle:
                r = cycle.index(n)
                if i < r:
                    cycle = cycle[: i + 1] + cycle[r:]
                else:
                    cycle = cycle[r : i + 1]
                i = cycle.index(v)

    return cycle


N, M = [int(i) for i in input().split()]

AB = [list() for _ in range(0, N)]
for _ in range(0, M):
    A, B = [int(i) - 1 for i in input().split()]
    AB[A].append(B)

# print("AB:")
# for i in AB:
#   print(i)
cycle = dfs_2(N, AB)
# print("cycle:", cycle)
if cycle:
    cycle = find_smaller_cycle(cycle, AB)

    print(len(cycle))
    for v in cycle:
        print(v + 1)
else:
    print(-1)
