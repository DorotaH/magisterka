h, n = map(int, input().split())
print("YNeos"[h > sum(map(int, input().split())) :: 2])
