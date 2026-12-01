def resolve():
    inf = 10**10 + 1
    N = int(input())
    A = [int(x) for x in input().split(" ")]
    # 一旦 A[i] - i + 1 を計算する。
    for i in range(N):
        A[i] -= i + 1
    A.sort()
    # 中央値を b とする。
    if len(A) % 2:
        b = A[len(A) // 2]
    else:
        center = len(A) // 2
        b = round((A[center - 1] + A[center]) // 2)

    ans = sum(abs(A[i] - b) for i in range(N))
    print(ans)


resolve()
