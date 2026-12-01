n, q = list(map(int, (input()).split()))
numbers = list(map(int, (input()).split()))
b = min(numbers)
c = max(numbers)
for _ in range(q):
    t = int(input())
    if not (t >= b and t <= c):
        print("No")
    else:
        print("Yes")
