Welcome to our version of Password Migration on an SQLite Database! 

Setup: 
- Recommended: I recommend downloading the extension SQLite by alexcvzz for a visualization of the database while running.
- If the database is not populated:
  - run the following commands (if py does not work, try python):
    -  py setupdb.py
    -  py update.py
    -  py update2.py
- Once your database is set up and populated, you can start running the migration!
- To log in, enter "py login.py" (if Python worked, instead go ahead and run it with that):
  - Once prompted with "Username:", enter a username of your choosing and subsequently a password.
  - One of four options will happen once the username and password are entered.
    1. "Successfully migrated password" - The user's password has successfully been changed from an MD5 hash to an Argon2 Hash.
    2. "Username or Password is invalid" - This could be one a) the user does not exist or b) the username or password is incorrect.
    3. "Account is locked for 120 seconds" - The user has been attempted to log-into to many times.
    4. "Password needs to be reset" - User has not logged in within the window given for the migration so the password needs to be reset.
   
    5. *NEEDS TO BE COMEPLTED 
