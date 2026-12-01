a, b, c = map(int, input().split())
list = [a, b, c]

list.sort()
if not list[0] + list[1] == list[2]:
    print("No")
else:
    print("Yes")
