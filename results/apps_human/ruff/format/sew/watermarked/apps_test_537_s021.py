l = input()
n, k = l.split(" ")
n = int(n)
k = int(k)
winmax = n / 2
nd = winmax / (1 + k)
nd = int(nd)
print(str(nd) + " " + str(nd * k) + " " + str(n - ((k + 1) * nd)))
