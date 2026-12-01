import statistics

n = int(input())
x = list(map(int, input().split()))

for _ in range(n):    
    x[_] -= (_ + 1)

x.sort()

value = sum(abs(_ - x[n // 2]) for _ in x)
print(value)
