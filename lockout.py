from datetime import datetime, timedelta 

maxattempts = 5
lockoutseconds = 120 

def checklockout(lockedtil):
    if lockedtil is not None:
        locktime = datetime.fromisoformat(lockedtil)

        if datetime.now() < locktime:
            return True
    
    return False 

def failed_login(username, failed_logins, cursor, conn):
    failed_logins += 1
    lockedtil = None
    print("Failed login: ", failed_logins)


    if failed_logins >= maxattempts:
        lockedtil = datetime.now() + timedelta(seconds=lockoutseconds)
        lockedtil = lockedtil.isoformat()
        print("Account locked for 120 seconds.")

    cursor.execute(""" 
        UPDATE users 
        SET failed_logins = ?, lockedtil = ?
        WHERE username = ?
    """, (failed_logins, lockedtil, username))

    conn.commit() 

def reset_login(username, cursor, conn):
    cursor.execute(""" 
        UPDATE users
        SET failed_logins = 0, lockedtil = NULL
        WHERE username = ? 
    """, (username,))

    conn.commit() 
