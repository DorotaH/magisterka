N = input()
i = list(map(int, input().split()))

if sum(i) - max(i) > max(i):
    print("Yes")
else:
    print("No")
