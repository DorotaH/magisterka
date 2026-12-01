import sys

input = sys.stdin.readline
N, A = int(input()), list(map(int, input().split()))
A.sort()
print(A[N - 1] - A[0])
