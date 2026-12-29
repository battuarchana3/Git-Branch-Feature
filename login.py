# Login page of Project

print("Welcome to the Login Page")
username = input("Enter your username: ")
password = input("Enter your password: ")

if username == "admin" and password == "password":
    print("login successfully")
else:
    print("Login failed. Please try again.")