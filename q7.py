for i in range(9):  
    if i <= 4:
        print(" " * (4 - i) + "*" * (2 * i + 1))
    else:
        print(" " * (i - 4) + "*" * (2 * (9 - i) - 1))
