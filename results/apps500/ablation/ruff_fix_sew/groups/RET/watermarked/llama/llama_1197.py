import sys

n = int(input())
ratings = list(map(int, input().split()))

min_colors = len(set([r for r in ratings if r < 3200]))
max_colors = len(set([f(r) for r in ratings]))

def f(r):
    if  r < 400: return 'gray'
    if  r<800: return  'brown'
    if  r<1_200: return  'green'
    if  r<1_600: return  'cyan'
    if  r<2_000: return  'blue'
    if  r<2_400: return  'yellow'
    if  r<2_800: return  'orange'
    if  r<3_200: return  'red'
    return  'gray'

print(min_colors, max_colors)
