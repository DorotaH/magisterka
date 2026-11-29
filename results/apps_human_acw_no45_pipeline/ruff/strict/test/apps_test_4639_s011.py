t = int(input())
for _ in range(t):
    n, k = list(map(int, input().split()))
    i = 1
    while i < k:
        k -= i
        i += 1
    s = n * ["a"]
    s[-i - 1] = "b"
    s[-k] = "b"
    print("".join(map(str, s)))
