username = input("enter the username:")


if username == "admin":
    password = input("Enter the password:")
 
    #Nested condition
    if password == "1234":
        print("login succesfully")
    else:
        print("wrong password")

else:
    print("Invalid username")
 
