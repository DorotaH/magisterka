n, a = int(input()), list(map(int, input().split()))
d = [min(i - 1, 10**6 - i) for i in a]
print(max(d))
