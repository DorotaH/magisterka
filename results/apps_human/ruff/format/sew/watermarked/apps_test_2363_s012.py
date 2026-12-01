def larger(a, b, count):
    if 0 == b:
        return count

    if b < a:
        a, b = b, a

    count += b // a
    count = larger(a, b % a, count)
    return count


testCase = input()
for _ in range(int(testCase)):
    a = list(map(int, input().split(" ")))
    print(larger(a[0], a[1], 0))
