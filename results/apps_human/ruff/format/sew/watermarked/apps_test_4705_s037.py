"""
055 abc055_a Restaurant
https://atcoder.jp/contests/abc055/tasks/abc055_a
"""

price = 800
bonus, n = 200, int(input())

print(((price * n) - (bonus * (n // 15))))
