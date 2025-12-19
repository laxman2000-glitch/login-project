class data:
    def __init__(self,username,email,password,biograph):
        self.username = username
        self.email = email
        self.password = password
        self.biograph = biograph

    def name(self):
        return self.username

    def biograph1(self):
        return self.biograph