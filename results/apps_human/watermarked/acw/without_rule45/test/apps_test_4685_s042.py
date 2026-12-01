abc = list(map(int, input().split()))
k = int(input())
abc.sort()
print(sum(abc[:2] , (2 ** k) * abc[-1]))
