n, x = map(int, input().split())
xs = [int(i) for i in input().split()]
smaller_than_x = [p for p in xs if x > p]
print(x - len(smaller_than_x) + int(x in xs))
