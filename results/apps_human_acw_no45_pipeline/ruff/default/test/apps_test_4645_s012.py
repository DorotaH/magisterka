t = int(input())

for _ in range(t):
    n = int(input())

    if 3 >= n:
        print("-1")
        continue

    ans = [2, 4, 1, 3]

    m = 4
    idx = 1

    while m < n:
        m = 1 + m
        ans.append(m)

        m = 1 + m
        if m <= n:
            idx = 1
            while len(ans) > idx:
                if (
                    m - ans[idx - 1] >= 2
                    and m - ans[idx - 1] <= 4
                    and m - ans[idx] >= 2
                    and m - ans[idx] <= 4
                ):
                    break
                idx = idx + 1
            ans.insert(idx, m)

    for p in ans:
        print(p, end=" ")
    print("\n")
