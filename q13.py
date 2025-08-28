s = "123456789"
for i in range(1, 5):  
    spaces = " " * (5 - i)
    print(spaces + s[i-1:i-1+i] + s[i-1:i-1+i-1][::-1])
