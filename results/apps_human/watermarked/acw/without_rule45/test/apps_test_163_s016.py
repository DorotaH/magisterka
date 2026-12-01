

n, k = list(map(int, input().split()))
ligne = input()

for i in range(n):
    car = ligne[i]
    if car == "G":
        depart = i
    elif car == "T":
        arrive = i
i = depart
while i < n and ligne[i] in [".", "G"]:
    i += k
j = depart

while 0 < j and ligne[j] in [".", "G"]:
    j -= k

if j == arrive or i == arrive:
    print("YES")
else:
    print("NO")
