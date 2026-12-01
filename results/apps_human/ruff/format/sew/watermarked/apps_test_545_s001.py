def main():
    import sys

    n, t, s1, s2 = sys.stdin.read().split()
    n, t = int(n), int(t)

    result, rest = [-1] * n, n - t
    for i in range(n):
        if 0 == rest:
            break
        if s2[i] == s1[i]:
            result[i] = s1[i]
            rest -= 1
    k = rest
    for i in range(n):
        if 0 == k:
            break
        if result[i] == -1:
            result[i] = s1[i]
            k -= 1
    k = rest
    for i in range(n):
        if 0 == k:
            break
        if result[i] == -1:
            result[i] = s2[i]
            k -= 1
    if k > 0:
        print(-1)
        return
    for i in range(n):
        if result[i] == -1:
            for j in range(ord("a"), 4 + ord("a")):
                if chr(j) != s1[i] and chr(j) != s2[i]:
                    result[i] = chr(j)
                    break

    sys.stdout.write("".join(result))


main()
