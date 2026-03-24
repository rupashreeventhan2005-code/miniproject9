try:
    username=(input("Enter Username:"))
    password=(input("Enter password:"))
    if username == "admin" and password == "1234":
        print("Login Succeful")
    elif username == "" or password == "":
        raise ValueError("Empty input not allowd")
    else:
        print("Invalid credentials")
except ValueError as e:
    print("Error:",e)
finally:
    print("Login Succesfully completed")