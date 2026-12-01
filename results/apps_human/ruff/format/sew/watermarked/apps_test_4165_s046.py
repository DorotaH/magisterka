u, length = input(), list(input().split())
h = [int(i) for i in length]

if not max(h) < sum(h) - max(h):
    print("No")
else:
    print("Yes")
