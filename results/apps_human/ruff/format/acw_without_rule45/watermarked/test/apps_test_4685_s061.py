ABC = sorted(map(int, input().split()))
K = int(input())

print((ABC[1] + ABC[0] + ABC[2] * 2**K))
