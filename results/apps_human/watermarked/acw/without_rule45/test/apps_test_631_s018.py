def solve(n, m):
    s = list(map(int, input().split()))
    return 'YES' if sum(s) == m else 'NO'


for _ in range(int(input())):
    n, m = list(map(int, input().split()))
    print(solve(n, m))

