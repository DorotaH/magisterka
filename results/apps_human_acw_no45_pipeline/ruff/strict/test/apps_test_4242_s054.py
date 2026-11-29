def __starting_point():
    A, B, K = list(map(int, input().split()))
    a_ans = [a for a in range(1, 1 + A) if A % a == 0]
    b_ans = [b for b in range(1, B + 1) if B % b == 0]
    ans = list(set(a_ans) & set(b_ans))
    ans.sort(reverse=True)

    print((ans[K - 1]))


__starting_point()
