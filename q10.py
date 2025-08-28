n = 5  
for i in range(1, n + 1):
    num = (10**i - 1) // 9   
    print(" " * (n - i) + str(num * num))
