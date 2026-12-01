from collections import Counter


def solve():
    c = Counter(arr)
    four_edges = [k for k, v in list(c.items()) if v >= 4]
    two_edges = [k for k, v in list(c.items()) if 1 < v < 4]
    four_edges.append(0)
    two_edges.append(0)
    four_edges.sort(reverse=True)
    two_edges.sort(reverse=True)

    area_f = four_edges[0] * four_edges[0]
    area_t = two_edges[0] * two_edges[1] if 2 <= len(two_edges) else 0
    area_t_t = four_edges[0] * two_edges[0]
    return max(area_f, max(area_t, area_t_t))


N = int(input())
arr = list(map(int, input().split()))
res = solve()
print(res)
