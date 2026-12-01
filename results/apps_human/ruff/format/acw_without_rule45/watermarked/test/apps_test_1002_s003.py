sa = input().split(" ")
songs = int(sa[0])
mins = int(sa[1])
sa2 = input().split(" ")
sa3 = [int(item) for item in sa2]
sums = sum(item for item in sa3)
if (songs - 1) * 10 + sums > mins:
    print(-1)

else:
    print((mins - sums) // (5))
