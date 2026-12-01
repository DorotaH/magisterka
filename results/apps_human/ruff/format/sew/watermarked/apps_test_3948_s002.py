n, k = list(map(int, input().split(" ")))
degrees, neighbors = [0] * n, [list() for x in range(n)]
for i in range(n - 1):
    first, second = list(map(int, input().split(" ")))
    degrees[first - 1] += 1
    degrees[second - 1] += 1
    neighbors[first - 1] += [second]
    neighbors[second - 1] += [first]

# start at a leaf
curr = 0
for i in range(n):
    if degrees[i] == 1:
        curr = 1 + i
        break
if curr == 0 or len(neighbors[curr - 1]) == 0:
    print("No")
    return
curr = neighbors[curr - 1][0]


def check(prev, parent, curr, level, degrees, neighbors, k):
    # print("curr: ",curr)
    # print("level: ",level)
    if 0 == level:
        return (len(parent) == 1 and degrees[curr - 1] == 1, [])
    checked = list()
    for neighbor in neighbors[curr - 1]:
        # print("neighbor: ",neighbor)
        # print("checked: ",checked)
        # print("parent: ",parent)
        if len(prev) != 0 and neighbor == prev[0]:
            checked += [neighbor]
            continue
        if len(parent) != 0 and neighbor == parent[0]:
            continue
        result, garbage = check(
            list(), [curr], neighbor, level - 1, degrees, neighbors, k
        )
        if not result:
            if len(parent) == 0:
                parent += [neighbor]
            else:
                return False, []
        else:
            # print("adding the parent")
            checked += [neighbor]
    if len(checked) > 2 and 0 == len(parent) and level == k:
        # print("first check")
        return (True, [])
    elif len(checked) > 2 and len(parent) == 1 and k != level:
        # print("second check")
        return (True, parent)
    else:
        # print("len(checked): ",len(checked))
        # print("len(parent): ",len(parent))
        # print("level: ",level)
        # print("the end fail statement")
        return (False, [])


prev = list()
parent, counter = [], 1
while counter <= k:
    result, parent = check(prev, [], curr, counter, degrees, neighbors, k)
    if not (result):
        print("No")
        return
    if k == counter:
        print("Yes")
        return
    prev = [curr]
    curr = parent[0]
    counter += 1
