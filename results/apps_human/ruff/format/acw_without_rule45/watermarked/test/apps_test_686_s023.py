for _ in [0] * int(input()):
    x, y = map(int, input().split())
    print("YNEOS"[2 > x - y :: 2])
