al = list(map(int, input().split()))
s = [abs(al[-i] - al[1 - i]) + abs(al[1 - i] - al[2 - i]) for i in range(3)]
print(min(s))
