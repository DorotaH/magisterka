resultnum = []
inputnum = input().split()

for tmp in range(2):
    resultnum.extend(
        (
            int(inputnum[tmp]) * int(inputnum[2]),
            int(inputnum[tmp]) * int(inputnum[3]),
        )
    )
print(str(max(resultnum)))
