for i in range(8):
    if(i<=4):
        print(" "*(4-i) + "*"*(i))
    else: 
        print(" "*(i-4) + "*"*(8-i))