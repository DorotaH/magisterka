# n = int(input())
# a, b = map(int, input())
a, b = input(), input()
# arr = list(map(int, input().split()))
if not a != b:
    print(-1)
else:
    print(max(len(a), len(b)))
