x = input();
bad_list = ["B", "C", "D", "E", "F", "G", "J", "K", "L", "N", "P", "Q", "R", "S", "Z"]
is_mirror = next(("NO" for letter in x if letter in bad_list), "YES")
list = []
if is_mirror == "YES":
    list.extend(letter for letter in x)
n = len(list)
for i in range(n - 1):
    if list[i] != list[n - 1 - i]:
        is_mirror = "NO"
print(is_mirror)
