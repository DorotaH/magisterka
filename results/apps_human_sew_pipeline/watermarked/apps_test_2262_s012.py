n = int(input())
s = list(map(set, input().split()))
final = list()
for i in s:
    for  j in  final:
        if  j == i:
            break
    else:
        final.append(i)
print(len(final))