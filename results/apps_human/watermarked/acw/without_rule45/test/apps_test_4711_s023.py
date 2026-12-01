a, b, c = map(int, input().split())

bell_list = [a + b, b + c, a + c]
print(min(bell_list))
