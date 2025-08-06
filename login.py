username = str(input('Enter the user name:'))
pswd = input("Enter the password :")
user = None
password = None
while username != user and pswd != password:
    user = str(input('Enter the user name:'))
    password = input("Enter the password :")
    print("\n")
    print("your password is wrong Enter again..........")
print("Username :",user)
print("Pswd :",password)
print("Your welcome !!!!")
