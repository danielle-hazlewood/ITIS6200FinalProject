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
    2. "Username or Password is invalid" - This could be because a) the user does not exist or b) the username or password is incorrect.
    3. "Account is locked for 120 seconds" - The user has been attempted to log-into to many times.
    4. "Password needs to be reset" - The user has not logged in within the window given for the migration, so the password needs to be reset.

Our Mechanisms: 
  Re-Hash on Next Login:
    - Our database is based on a rehash on next login. This means after the migration is deployed the next time the user logs in, the system will hash to MD5 and verify that the password hash matches the stored hash value. Once verified, that password is run through argon2id and stored in the database. 
  Rate-limiting and Lockout:
    - We have installed a rate-limiter and lockout to disable logins for an account that has too many attempts. After 5 incorrect attempts, a message is displayed letting the user know that their account is locked for 120 seconds. We chose 5 so if someone can not remember their password or spells something wrong, they have some wiggle room before the account is locked but not unlimited. While 120 seconds is a long lockout, our thought is that while it is inconvenient for the user, hopefully the long wait time deters an attacker. 
  Migration Deadline: 
    - After migration is deployed, if a user has not logged in after December 30th, 2026, they will be prompted to change their password. This allows for the user's account to stay secure and not have a vulnerable password in the database for a long time after the deployment is completed. 

Success Case: 
  Our success case is that a user logs into their account using the "py login.py" function and is able to log in and see the "Successfully migrated password" message.
    - When the user gets this message, it means their password was successfully verified, and the stored value was updated to the argon2 hash in the system. 
  Another success case is when a user logs in and receives the "Password needs to be reset" message.
    - When this message is displayed, the system has recognized that the user has not logged in since before the migration and the deadline has passed. The user is able to update their password, which is then stored as an argon2 hash. 

Failure Case:
There are many failure and misuse cases with our project. Since we are assuming that an attacker already has the database values, then an attack that would be easily successful is a rainbow table or an offline attack.
  Rainbow Table:
    - A rainbow table attack is an attack that uses a list of precomputed hashes that is then referred to and checked for matches. When a match is made, it is traced back to a word that is the password for the user. 
  Offline Attack: 
    - Offline attacks use the attacker's external devices to perform a cracking of the known hashes to determine the values. Similar to the rainbow tables attack, the values are exposed, thus giving an attacker the user's password. 
