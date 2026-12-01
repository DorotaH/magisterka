def solve(n, k, s):
    nextone, last = [-1] * n, float("inf")
    for i in reversed(range(n)):
        if s[i] == "1":
            last = i
        nextone[i] = last
    prev, sol = float("-inf"), 0
    for i in range(n):
        if s[i] == "1":
            prev = i
        else:
            if i - prev > k and nextone[i] - i > k:
                sol += 1
                prev = i
    return sol


t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    s = input()
    print(solve(n, k, s))
