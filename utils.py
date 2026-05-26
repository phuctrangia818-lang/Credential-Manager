import os
def clear_screen(): 
    os.system('cls' if os.name == 'nt' else 'clear') 
def ask_again(): 
    again = input('Do you want to continue using: ').lower().strip() 
    return again == 'yes'
def greet(): 
    print('Thanks for using our app!') 
def introduce(): 
    print('=== Welcome to Security & Credentials Manager App ===')
    print('This is where you can save and manage your credentials for security purposes.') 
def show_option(): 
    print('=== Options ===')
    print('1. Save Credentials ') 
    print('2. Search Credentials ') 
    print('3. Update Credentials ') 
    print('4. Show All Credentials') 
    print('5. Remove Credentials') 
    print('6. Remove All Credentials ')
    print('7. Check Credentials Password')
    print('8. Password Checking')
    print('9. Generate Strong Password')
    print('10. Change App Password')
    print('11. Exit')