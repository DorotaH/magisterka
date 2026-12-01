import sys

K, X = map(int, next(sys.stdin).split())
print("Yes" if 500 * K >= X else "No")
