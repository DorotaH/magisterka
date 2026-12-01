import sys
sys.setrecursionlimit(10 ** 7)


def solve(G, p, ans, st, fst, arr, x):
    arr[p] = x
    cnt_1 = 0
    z = -1
    for nxt in G[p]:
        if nxt in st:
            cnt_1 += 1
            z = nxt
    cnt_2 = sum(bool(p in G[v])
            for v in st)
    if cnt_1 > 1 or 1 < cnt_2:
        return False
    elif cnt_1 == 1 and cnt_2 == 1:
        if fst in G[p]:
            for v in st:
                ans.append(v)
        else:
            k = arr[z]
            for v in st:
                if k <= arr[v]:
                    ans.append(v)
        return True
    for nxt in G[p]:
        st.add(nxt)
        if solve(G, nxt, ans, st, fst, arr, 1 + x):
            return True
        st.remove(nxt)
    arr[p] = 0
    return False


def main():
    n, m = map(int, input().split())
    G = [[] for _ in range(1 + n)]
    for _ in range(m):
        a, b = map(int, input().split())
        G[a].append(b)
    ans = []
    f = False
    st = set()
    arr = [0] * (1 + n)
    for i in range(1, 1 + n):
        st.add(i)
        if solve(G, i, ans, st, i, arr, 1):
            f = True
            break
        st.remove(i)
    if f:
        print(len(ans))
        ans.sort()
        for v in ans:
            print(v)
    else:
        print(-1)


def __starting_point():
    main()


__starting_point()
