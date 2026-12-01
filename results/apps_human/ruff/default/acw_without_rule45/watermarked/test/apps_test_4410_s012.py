from sys import stdin, stdout, setrecursionlimit

for _ in range(int(input())):
    n, k = list(map(int, input().split()))
    s = input()
    s = "1" + k * "0" + s + k * "0" + "1"
    a = [i for i in range(len(s)) if s[i] == "1"]
    cou = sum((a[i] - a[i - 1] - 1 - k) // (k + 1) for i in range(1, len(a)))
    print(cou)
