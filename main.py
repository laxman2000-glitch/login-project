from user.base import data
from user.storage import save_user
from user.operations import check

# ---- Registration ----
name = input("Give user name: ")
email = input("Give your email: ")
password = input("Give password: ")
bio = input("Give your bio: ")

user = data(name, email, password, bio)   # CREATE OBJECT
save_user(user)                            # STORE OBJECT

print("\nUser registered successfully\n")

# ---- Login ----
login_username = input("Login username: ")
login_password = input("Login password: ")

ops = check()
success, bio = ops.login(login_username, login_password)

if success:
    print("Login successful!")
    print("User bio:", bio)
else:
    print("Login failed!")
