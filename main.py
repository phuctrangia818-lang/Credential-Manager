from manager import CredentialsManager
from security import Security
from storage import load_credentials, save_credentials
from utils import clear_screen, ask_again, greet, introduce, show_option
import hashlib
FILENAME = 'data.json' 
credential_app = CredentialsManager() 
credential_app.credentials = load_credentials(FILENAME)  
security_app = Security() 
if len(credential_app.credentials) != 0 and isinstance(credential_app.credentials[0],str): 
    security_app.password = credential_app.credentials[0] 
    credential_app.credentials.pop(0) 
def main(): 
    is_first_time = True
    is_verified = False
    while True:
        if not security_app.password: 
            password = input('What is this app permanent password: ') 
            hashed_password = hashlib.sha256(
                password.encode()
            ).hexdigest() 
            security_app.password = hashed_password
        else: 
            if not is_verified:
                correct_password = False
                for _ in range(3): 
                    password = input('What is this app password: ')
                    if hashlib.sha256(password.encode()).hexdigest() == security_app.password: 
                        correct_password = True
                        break 
                if correct_password: 
                    is_verified = True
                    clear_screen() 
                    print('Verification successful!') 
                else: 
                    print('Verification failed!') 
                    return 

        if is_first_time: 
            introduce() 
            is_first_time = False
        else: 
            clear_screen() 
        show_option() 
        option = int(input('What is your option: ')) 
        if option == 1: 
            credential_app.save_credentials() 
            save_credentials(FILENAME,credential_app.credentials) 
        elif option == 2: 
            credential_app.search_credentials() 
        elif option == 3: 
            credential_app.update_credentials() 
            save_credentials(FILENAME,credential_app.credentials) 
        elif option == 4: 
            credential_app.show_credentials() 
        elif option == 5: 
            credential_app.remove_credentials() 
            save_credentials(FILENAME,credential_app.credentials) 
        elif option == 6: 
            credential_app.clear() 
            save_credentials(FILENAME,credential_app.credentials) 
        elif option == 7: 
            credential_app.check_credential_password() 
        elif option == 8: 
            password = input('What is your password: ') 
            is_strong = security_app.password_checker(password) 
            print('Yes, your password is strong.') if is_strong else print('No, password is not strong.')
        elif option == 9: 
            print(f'Strong Password Generated: {security_app.password_generator()}') 
        elif option == 10: 
            new_password = input('What is your new password: ') 
            new_hashed_password = hashlib.sha256(new_password.encode()).hexdigest()
            security_app.change_app_password(new_hashed_password) 
            print(f'Your password is successfully changed to {new_password}')
        elif option == 11: 
            greet()  
            break
        else: 
            print('Invalid choice!') 
        if ask_again(): 
            continue
        else: 
            greet()  
            break
    credential_app.credentials.insert(0,security_app.password) 
    save_credentials(FILENAME,credential_app.credentials) 
if __name__ == '__main__': 
    main() 