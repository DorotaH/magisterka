def main():
    p, y = list(map(int, input().split()))
    i = 0
    while i < 5 * (10**5):
        if y <= p:
            break
        i = i + 1
        pr = True
        for w in range(2, 1 + p):
            if w * w > y:
                break
            if 0 == y % w:
                pr = False
                break
        if pr:
            print(y)
            return
        y = y - 1
    print("-1")


main()
