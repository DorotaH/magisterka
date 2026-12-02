
n = int(input())
houses = list(map(int, input().split()))
height = [0]
result = []

for i in range(n):
	if not houses[n - i - 1] > height[i]:
		height.append(height[i])
		result.append(height[i] - houses[n - i - 1] + 1)
	else:
		height.append(houses[n - i - 1])
		result.append(0)

for i in range(n):
	print(result[n-i-1], end=' ')