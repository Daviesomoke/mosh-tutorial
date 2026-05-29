weight= int(input("weight :"))

unit= input("(L)bs :  or (k)gs :")

if unit == ("L"):

    converted = weight * 0.45 

    print(f" you are {converted} kgs")

else :

    converted = weight / 0.45  

    print(f"your are {converted} kgs")    