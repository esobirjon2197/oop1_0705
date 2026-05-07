
class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.__password = password

    def login(self, pw):
        print(pw == self.__password)

    def change_password(self, old, new):
        if old == self.__password:
            self.__password = new
            print("Password changed")

    def info(self):
        pass


u1 = User("ali", "a@gmail.com", "1234")
u1.login("1234")
u1.change_password("1234", "5678")
u1.login("1111")

