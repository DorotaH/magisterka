a, b = map(int, input().split())

a_list = [a + b, a - b, b * a]

print(max(a_list))
