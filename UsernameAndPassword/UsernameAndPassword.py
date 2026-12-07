#UsernameAndPassword.py


"""
This program will take a list of registered usernames and passwords. 
It'll have a user enter their username, if it is not a registered username it
will tell the user. If they enter a registered username it will ask for a password.
If they do not enter the password associated with their account it will prompt the user.
"""

usernames = []
passwords = []
status = "invalid"

with open("usernamesAndPasswords-2.text", mode = "r") as usernamesAndPasswords:
    for record in usernamesAndPasswords:
        username,password = record.split()
        usernames += [username]
        passwords += [password]
        
        
inp_username = input("Username: ")

for i in range(len(usernames)):
    if usernames[i] == inp_username:
        status = "valid"

if status == "invalid":
    print(f"{inp_username} is not found.")

        
if status == "valid":
    inp_password = input("Password: ")
    if inp_password in passwords:
        
        if passwords.index(inp_password) == usernames.index(inp_username):
            print("Login Succesful.")
        
    if inp_password not in passwords:
        print("Invalid Password.")