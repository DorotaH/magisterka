direction = input()
text = input()

if direction == "L":
    _to = "wertyuiopsdfghjkl;xcvbnm,./"
    _from = "qwertyuioasdfghjklzxcvbnm,."

elif direction == "R":
    _to = "qwertyuioasdfghjklzxcvbnm,."
    _from = "wertyuiopsdfghjkl;xcvbnm,./"

table = text.maketrans(_from, _to)
print(text.translate(table))
