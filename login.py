from getpass import getpass
import logging

#Set up logging to record failed login attempts.
logging.basicConfig(
    filename='auth_log.txt', 
    level=logging.WARNING, 
    format='%(asctime)s - %(levelname)s - %(message)s'
    )

attempts = 0 
while attempts < 3: 
    username = input("Enter your username: ") 
    password = getpass("Enter your password: ") 
    
    if not username:
        print("Username cannot be empty.")
        attempts += 1
    elif len(password) < 6 or len(password) > 12: 
        print("Password must be between 6 and 12 characters.") 
        attempts += 1
    else:    
        print(f"Welcome {username}!") 
        break 
    
    if attempts == 3:
        logging.warning(f"Failed login attempts for username: {username}")
        print("Too many failed attempts. Please try again later.") 
    
    
    

