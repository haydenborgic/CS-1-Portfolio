#UserInformation.py

"""
This program will use a custom class and function. It will take the first name,
last name, street address, town, state, and email for as many people as the user would like.
It will then register and print the user number and their info.
"""

class UserInformation:
    """UserInformation Class is used to store user's first and last name, address,
    town, state, and email."""
    
    
    
    def __init__(self, first, last, address, town, state):
        self.first = first
        self.last = last
        self.address = address
        self.town = town
        self.state = state
        
        
        
        
    def display_name(self):
        """This mehtod displays the user's name.""" 
        self.first = self.first.upper()
        self.last = self.last.upper()
        print(f"{self.last}, {self.first}")
    
    
    def display_address(self):
        """This method will display the user's address."""
        self.address = self.address.upper()
        self.town = self.town.upper()
        self.state = self.state.upper()
        print(f"{self.address}\n{self.town}, {self.state}")
        
users = 0    
        
user_stat = input("Enter STOP to end. Press any key + ENTER to continue: ")
user_stat = user_stat.upper()

while user_stat != "STOP":
    users += 1
    user_FirstName = input("Enter your first name: ")
    user_FirstName = user_FirstName.upper()
    if user_FirstName == "STOP":
        break
    user_LastName = input("Enter your last name: ")
    user_LastName = user_LastName.upper()
    if user_LastName == "STOP":
        break
    user_address = input("Enter your street address: ")
    user_address = user_address.upper()
    if user_address == "STOP":
        break
    user_town = input("Enter your town: ")
    user_town = user_town.upper()
    if user_town == "STOP":
        break
    user_state = input("Enter your state: ")
    user_state = user_state.upper()
    if user_state == "STOP":
        break
    user_email = input("Enter your email: ")
    user_email = user_email.lower()
    if user_email == "stop":
        break
    user_list = UserInformation(user_FirstName, user_LastName, user_address, user_town, user_state)
    
    print(f"\nUser {users}:")
    user_list.display_name()
    user_list.display_address()
    print(f"{user_email}")
    
    print()
    
    user_stat = input("Enter STOP to end. Press any key + ENTER to continue: ")
    user_stat = user_stat.upper()
 
        
    