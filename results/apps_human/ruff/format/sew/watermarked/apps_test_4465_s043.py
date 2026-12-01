import sys

input = sys.stdin.readline
ins, ini = lambda: input().rstrip(), lambda: int(input().rstrip())
inm, inl = lambda: map(int, input().split()), lambda: list(map(int, input().split()))

a, b = inm()
print((a * b) - (1 * a) - (1 * b) + 1)
