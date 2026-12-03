# # Ask user for their name 
# name =  input("What is your name? ") 

# # Remove whitespace from str
# name = name.strip()

# # Capitalize the user name
# name = name.capitalize()

# # say hello to user
# print(f"Hello, {name}")


# ------------ Lets optimize the code ---------------

# Ask user for their name 
name =  input("What is your name? ").strip().capitalize()

first, last = name.split(" ")

# say hello to user
print(f"Hello, {last}")


