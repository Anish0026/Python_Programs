class Temperature:
    def __init__(self,temp=0):
        self.temp=temp
    @property
    def temp(self):
        '''getter: return the internal value of the temperature'''
        print("Geting temperature :- ")
        return self._temp
    @temp.setter
    def temp(self,value):
        if value < -273:
            raise ValueError("Themperature is not possible under -273")
        self._temp=value
try:
    temp1=Temperature(34)
    print(temp1.temp)
    temp1.temp=90
    print(temp1.temp)
    temp1.temp=-300
    print(temp1.temp)
except ValueError as e:
    print(e)

# one more example
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email  # Triggers @email.setter

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email address.")
        # Automatically normalize the data before storing
        self._email = value.strip().lower()

# --- Usage ---
user = User("alex_dev", "  Alex.Dev@Example.COM  ")
print(user.email)  # Output: alex.dev@example.com

user.email = "NEW.EMAIL@DOMAIN.COM"
print(user.email)  # Output: new.email@domain.com
