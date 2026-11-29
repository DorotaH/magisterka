input = __import__("sys").stdin.readline
MIS = lambda: map(int, input().split())

n, m = MIS()
A = input().split()
B = input().split()
for _ in range(int(input())):
    y = int(input()) - 1
    print(A[y % len(A)] + B[y % len(B)])
