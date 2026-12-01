def main():
    from sys import stdin, stdout

    rl = stdin.readline

    n = int(rl())
    a = [[int(x) for x in rl().split()] for _ in range(n)]

    a.sort()
    i = s = 0
    while n > i:
        end = a[i][1]
        while n > i and end >= a[i][0]:
            i += 1
            end = min(end, a[i][1]) if i < n else end
        s = s + 1

    stdout.write(str(s))


main()
