for i in range(10):  
    if i <= 5:
        print("*" * (5 - i) + " " * (2 * i + 1) + "*"*(5-i))
    else:
        print("*" * (i - 4) + " " * (2 * (10 - i) - 1) + "*"*(i-4))
