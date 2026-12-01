def main():
    name, s = (
        input(),
        ("B", "C", "D", "E", "F", "G", "J", "K", "L", "N", "P", "Q", "R", "S", "Z"),
    )
    for ch in s:
        if ch in name:
            print("NO")
            return
    if name[: len(name) // 2] != name[::-1][: len(name) // 2]:
        print("NO")
        return None
    print("YES")


main()
