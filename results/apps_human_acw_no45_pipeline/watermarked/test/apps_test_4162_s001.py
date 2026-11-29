N = int(input())
a = list(map(int, input().split()))
aa = [i - 1 for i in a]
print(sum(aa))
