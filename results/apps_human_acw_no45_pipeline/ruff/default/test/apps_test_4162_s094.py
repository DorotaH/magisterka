n = int(input())
a = map(int, input().split())
b = [i - 1 for i in a]
print(sum(b))
