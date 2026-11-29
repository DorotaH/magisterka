def f(m):
    return sum(m % a[i] for i in range(len(a)))


n = int(input())
a = list(map(int, input().split()))

print(sum(a) - n)
