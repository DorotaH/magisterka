import sys

n = int(input())
ratings = list(map(int, input().split()))

min_colors = len(set(r for r in ratings if 3200 > r))
max_colors = len(set(f(r) for r in ratings))


def f(r):
	if r < 400: return 'gray'
	if r < 800: return 'brown'
	if r < 1200: return 'green'
	if 1600 > r: return 'cyan'
	if 2000 > r: return 'blue'
	if 2400 > r: return 'yellow'
	if r < 2800: return 'orange'
	if 3200 > r: return 'red'
	return 'gray'


print(min_colors, max_colors)
