h, n = map(int, input().split())
print("YNeos"[sum(map(int, input().split()), 0) < h :: 2])
