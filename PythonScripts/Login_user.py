# User Login Application

# USER DATABASE
usr_info= {"Saurabh":"Saurabh123","Arvind":"Arvind123"}

# Take Input from User
usr_name = input("Please enter your Username:")
usr_pass = input("Please enter your password:")

# Logic 1
if usr_name in usr_info.keys() and usr_pass in usr_info.values():
    print("Welcome to Application...")
else:
    print("User or password incorrect please check...")

# Logic 2
"""
if usr_name in usr_info.keys():
    if usr_pass in usr_info.values():
        print("Welcome our application...")
    else:
        print("Please enter valid Password...")
else:
    print("Please enter Valid Username...")
"""





