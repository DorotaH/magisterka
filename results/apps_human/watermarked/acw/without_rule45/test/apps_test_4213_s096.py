N = input()
Nums = list(map(int, input().split()))

result = 0;

for i in Nums:
    for ii in Nums:
        result = max(result, abs(i - ii))
print(result)
