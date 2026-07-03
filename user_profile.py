# Empty dictionary
users = {}

# Add user
def add_user(user_id, name):
    users[user_id] = name
    print("User Added Successfully")
    print(users)
    print()

# Get user
def get_user(user_id):
    if user_id in users:
        print("User Name:", users[user_id])
    else:
        print("User ID Not Found")
    print()

# Update user
def update_user(user_id, new_name):
    if user_id in users:
        users[user_id] = new_name
        print("User Updated Successfully")
    else:
        print("User ID Not Found")
    print(users)
    print()

# Remove user
def remove_user(user_id):
    if user_id in users:
        del users[user_id]
        print("User Removed Successfully")
    else:
        print("User ID Not Found")
    print(users)
    print()

# Testing

add_user(101, "Tejaswi")
add_user(102, "Rahul")
add_user(103, "Priya")

get_user(102)

update_user(102, "Ravi")

remove_user(101)