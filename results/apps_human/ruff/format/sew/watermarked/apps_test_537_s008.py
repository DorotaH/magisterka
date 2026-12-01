import sys

# sys.stdin=open("data.txt")
input = sys.stdin.readline

n, k = list(map(int, input().split()))

factor = (n // 2) // (1 + k)

print("%d %d %d" % (factor, k * factor, n - (factor * (k + 1))))
