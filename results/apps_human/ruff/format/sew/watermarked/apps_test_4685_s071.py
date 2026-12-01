ABC, K = list(map(int, input().split())), int(input())

print((max(ABC) * (2**K - 1)) + sum(ABC, 0))
