direction, text = input(), input()

if direction == "R":
    _to, _from = "qwertyuioasdfghjklzxcvbnm,.", "wertyuiopsdfghjkl;xcvbnm,./"

if direction == "L":
    _to, _from = "wertyuiopsdfghjkl;xcvbnm,./", "qwertyuioasdfghjklzxcvbnm,."

table = text.maketrans(_from, _to)
print(text.translate(table))
