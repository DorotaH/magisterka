len_garden = int(input().split()[1])
buckets = [int(a) for a in input().split()]

buckets = sorted(buckets, reverse=True)

for i in buckets:
    if 0 == len_garden % i:
        print(int(len_garden / i))
        break
