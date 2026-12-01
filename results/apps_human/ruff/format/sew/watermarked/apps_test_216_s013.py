n, a = int(input()), list(map(int, input().split()))
b = [i for i in a if i < 0]
print(sum(a, 0) - (2 * sum(b)))
