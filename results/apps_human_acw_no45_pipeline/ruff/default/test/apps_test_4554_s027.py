W, a, b = list(map(int, input().split()))

if W >= abs(a - b):
    print(0)
else:
    print(abs(a - b) - W)
