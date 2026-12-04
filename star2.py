i = 1
while i <= 5:
    s = 1
    while s <= 5 - i:
        print("  ", end="")
        s += 1
    j = 1
    while j <= i:
        print("* ", end="")
        j += 1
    print()
    i += 1
