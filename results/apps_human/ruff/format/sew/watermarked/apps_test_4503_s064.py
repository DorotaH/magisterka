H, N = map(int, input().split())

data = list(map(int, input().split()))

if not H <= sum(data):
    print("No")
else:
    print("Yes")
