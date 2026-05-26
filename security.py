import random
class Security: 
    def __init__(self,password=''): 
        self.password = password
    def change_app_password(self,new_password:str): 
        self.password = new_password
    def password_checker(self,password:str): 
        if len(password) < 8: 
            return False
        contains_lowercase = False
        contains_uppercase = False
        special_characters = set('! @ # $ % ^ & * ( )')
        contains_special_chars = False
        contains_number = False
        for char in password: 
            if char.islower(): 
                contains_lowercase = True
            elif char.isupper(): 
                contains_uppercase = True
            elif char in special_characters: 
                contains_special_chars = True
            elif char.isdigit(): 
                contains_number = True
        if contains_lowercase and contains_uppercase and contains_number and contains_special_chars: 
            return True
        else: 
            return False
    def password_generator(self): 
        res = []
        alphabet = 'abcdefghijklmnopqrstuvwxyz'
        special_chars = '!@#$%^&*()'
        for _ in range(2): 
            res.append(str(random.randint(0,9))) 
        for _ in range(2): 
            res.append(random.choice(alphabet))
        for _ in range(2): 
            res.append(random.choice(alphabet).upper()) 
        for _ in range(2): 
            res.append(random.choice(special_chars))
        random.shuffle(res) 
        return ''.join(res)