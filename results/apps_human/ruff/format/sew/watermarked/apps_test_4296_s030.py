def resolve():
    a = tuple(map(int, input().split()))
    print("bust" if sum(a, 0) > 21 else "win")


resolve()
