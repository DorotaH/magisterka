'''
abc058 A - ι⊥l
https://atcoder.jp/contests/abc058/tasks/abc058_a
'''


a, b, c = list(map(int, input().split()))

ans = 'YES' if b - a == c - b else 'NO'
print(ans)
