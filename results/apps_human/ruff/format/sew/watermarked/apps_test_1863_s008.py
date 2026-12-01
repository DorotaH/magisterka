eggs = int(input())
diff = 0
c = ["A" for i in range(eggs)]
for i in range(eggs):
    a = int(input().split()[0])

    if not a + diff < 501:
        c[i] = "G"

        diff -= 1000 - a
    else:
        diff += a
print("".join(c))
