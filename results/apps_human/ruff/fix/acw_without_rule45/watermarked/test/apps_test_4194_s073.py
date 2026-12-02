radi = input()
list = radi.split(" ")
N = int(list[0])
days = input()
a = days.split(" ")
total = sum(int(items) for items in a)
if total > N:
    print(-1)
else:
    print(N - total)




