from user.storage import get_users

class check:
    def login(self,username,password):
        for user in get_users():
            if user.username==username and user.password==password:
                return True, user.biograph1()
            return False, None
