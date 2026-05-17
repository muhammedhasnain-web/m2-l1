a = int(input("enter your marke 1 "))
b = int(input("enter your marke 2 "))
c = int(input("enter your marke 3 "))
d = int(input("enter your marke 4 "))
e = int(input("enter your marke 5 "))
v = (a + b + c + d +e  ) / 5
if v in range (91 , 101 ) :
    print(" a 1 " )
elif v in range (81 , 91 ) :
    print(" a 2 " )
elif  v in range (71 , 81 ) :
    print(" b 1  " )
elif  v in range (61 , 71 ) :
    print(" b 2 " )
elif  v in range ( 51, 61 ) :
    print(" c 1 " )
else : 
    print(" you are faled")