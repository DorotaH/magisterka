n, m = map(int, input().split())
nsl = list(map(str, input().split()))
msl = list(map(str, input().split()))
q = int(input())
for _ in range(q):
    k = int(input())
    print(msl[(k - 1) % m] + nsl[(k - 1) % n])
