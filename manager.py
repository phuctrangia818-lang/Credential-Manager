import datetime
import uuid
class CredentialsManager: 
    def __init__(self): 
        self.credentials = [] 
    def save_credentials(self): 
        credential_id = str(uuid.uuid4())[:8] 
        application_name = input('What is your application name: ')
        user_name = input('What is your user name: ') 
        password = input('What is your password: ') 
        email = input('What is your email: ') 
        categories = {
            1: 'work', 
            2: 'gaming', 
            3: 'social', 
            4: 'banking'
        } 
        for index, category in categories.items():  
            print(f'{index}. {category}') 
        option = int(input('What is your category:'))
        notes = input('Any notes: ') 
        self.credentials.append({
            'credential_id': credential_id, 
            'application_name': application_name, 
            'user_name': user_name, 
            'password': password, 
            'email': email, 
            'category': categories[option], 
            'notes': notes,
            'created_at': datetime.datetime.now().strftime('%Y:%m/%d %H:%M:%S'),
            'updated_at': datetime.datetime.now().strftime('%Y:%m/%d %H:%M:%S')
        })
        print('Your credential is successfully saved!') 
        print(f'Its ID is {credential_id}.')
    def show_credentials(self): 
        print('===CREDENTIALS===')
        for index, credential in enumerate(self.credentials): 
            print(f'{index+1}. Name: {credential['application_name']} - ID: {credential['credential_id']}')
    def search_credentials(self): 
        application_name = input('Application name: ') 
        credential_id = input('What is its ID: ') 
        for credential in self.credentials: 
            if credential['application_name'] == application_name and credential['credential_id'] == credential_id: 
                print(f'==={credential['application_name']}===')
                print(f'ID: {credential['credential_id']}')
                print(f'User Name: {credential['user_name']}')
                print(f'Password: {credential['password']}')
                print(f'Email: {credential['email']}') 
                print(f'Category: {credential['category']}')
                print(f'Notes: {credential['notes']}')
                print(f'Created At: {credential['created_at']}')
                print(f'Updated At: {credential['updated_at']}')
    def remove_credentials(self): 
        application_name = input('Application name: ')
        credential_id = input('What is its ID: ')  
        for credential in self.credentials: 
            if credential['application_name'] == application_name and credential['credential_id'] == credential_id: 
                self.credentials.remove(credential) 
                print(f'{application_name} is successfully deleted from credential list.') 
                return
    def update_credentials(self): 
            application_name = input('What is your application name: ') 
            credential_id = input('What is its ID: ') 
            for credential in self.credentials: 
                if credential['application_name'] == application_name and credential['credential_id'] == credential_id: 
                    credentials_info = {
                        1: 'application_name', 
                        2: 'user_name', 
                        3: 'password',
                        4: 'email',
                        5: 'category',
                        6: 'notes',
                    }
                    for index, info in credentials_info.items(): 
                        print(f'{index}. {info}') 
                    option = int(input('What information do you want to change: ')) 
                    if option == 5: 
                        categories = {
                        1: 'work', 
                        2: 'gaming', 
                        3: 'social', 
                        4: 'banking'
                    } 
                        print('1.work')
                        print('2.gaming')
                        print('3.social')
                        print('4.banking')  
                        category = int(input('What category do you want to change (number) : '))
                        credential['category'] = categories[category] 
                        credential['updated_at'] = datetime.datetime.now().strftime('%Y/%m/%d %H:%M:%S') 
                        print(f'Your credential category is successfully updated to {categories[category]}')
                        return
                    else: 
                        new_val = input('What is its new version: ')
                        credential[credentials_info[option]] = new_val
                        print(f'Your credential {credentials_info[option]} is successfully updated to {new_val}') 
                        return 
    def clear(self): 
        self.credentials.clear() 
        print('All of your credentials are successfully deleted!') 
    def check_credential_password(self): 
        application_name = input('What is your application name: ') 
        ID = input('What is its ID: ') 
        from security import Security
        security = Security() 
        is_found = False
        for credential in self.credentials: 
            if credential['application_name'].lower().strip() == application_name.lower().strip() and credential['credential_id'].strip() == ID.strip(): 
                is_found = True
                if security.password_checker(credential['password']): 
                    print(f'{credential['password']} is a strong password for {credential['application_name']}')
                else: 
                    print(f'{credential['password']} is not a strong for {credential['application_name']}')
        if not is_found: 
            print('We could not find any credentials according to your given information.')