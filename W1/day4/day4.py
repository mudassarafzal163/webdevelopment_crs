def pasworrd_strength():
    password= " abc "
    length= len(password)
    if length < 8:
        print( " Weak ")
    elif length > 8:
        print( " Strong ")
    else:
        print("Medium ")



