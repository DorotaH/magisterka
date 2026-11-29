def main():
    n = int(input())
    a = []
    for _ in range(n):
        a.append(1)
        while 1 < len(a) and a[-1] == a[-2]:
            a.pop()
            a[-1] += 1

    print(" ".join(str(i) for i in a))


main()
