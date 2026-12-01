h1, m1 = list(map(int, input().split(":")))
h2, m2 = list(map(int, input().split(":")))

t1 = 60 * h1 + m1
t2 = h2 * 60 + m2
mid = (t2 + t1) // 2
print(f"{mid // 60:02}:{mid % 60:02}")
