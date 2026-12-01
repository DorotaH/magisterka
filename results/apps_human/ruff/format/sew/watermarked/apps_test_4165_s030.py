N, i = input(), list(map(int, input().split()))

if not max(i) < sum(i) - max(i):
    print("No")
else:
    print("Yes")
