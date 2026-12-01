n = int(input())
y = [input() for _ in range(n)]
for x in y:
        noop = 0
        lst1 = x.split()
        lst1 = [int(p) for p in lst1]
        ma = max(lst1)
        mi = min(lst1)

        while (ma != 0 and mi != 0):
                b = ma // mi
                ma = ma - mi * b
                temp = ma
                ma = mi
                mi = temp
                noop += b
        print(noop)
                
