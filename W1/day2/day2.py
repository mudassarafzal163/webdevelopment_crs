English= int((input("Enter the English marks out of 100: ")))
Math= int( input("Enter the Math marks  of 100:"))
Computer= int(input("Enter the computer marks oout of 100 :"))
if (0 < English > 100 or 0 < Math > 100 or 0 < Computer > 100):

    total_marks=300
    Obtained_marks= English+ Math + Computer
    print (f"Total: {Obtained_marks} / 300")
    percentage= Obtained_marks/total_marks*100
    print(percentage)

    if percentage >= 80:
        print(" A ")
        if percentage >= 90:
            print( " Excellent")
    elif percentage >= 60:
        print(" B")
    elif percentage >= 40:
        print(" C ")
    else:
        print( "FAIL")
else:
    (" enter marks above 0 and below 100")