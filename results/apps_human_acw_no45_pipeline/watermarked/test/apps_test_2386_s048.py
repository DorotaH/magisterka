
def resolve():
    N = int(input())
    A = list(map(int, input().split()))

    # list_B = |Ai-(x+i)| -> |(Ai-i)-x|
    # Bi = Ai-i -> |Bi-x|

    B = [a - i for i, a in enumerate(A, 1)]
    B.sort()
    x = B[N // 2]

    ans = sum(abs(x - b) for b in B)
    print(ans)


def __starting_point():
    resolve()


__starting_point()
