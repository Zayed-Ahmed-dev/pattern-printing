n = 5
for i in range(1, n+1):
    for j in range(1, i+1):
        if i == n or j == 1 or j == i:
            print(j if i == n else (1 if j == 1 else i), end="")
        else:
            print(" ", end="")
    print()
