# Example Insecure and Secure Code

# Insecure Code: SQL Injection Vulnerable
def insecure_login(cursor, username, password):
    query = "SELECT * FROM users WHERE username = '%s' AND password = '%s'" % (username, password)
    cursor.execute(query)
    return cursor.fetchall()

# Secure Code: Using Parameterized Queries (SQLite syntax with ?)
def secure_login(cursor, username, password):
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    return cursor.fetchall()


# ==========================
# Demo Execution
# ==========================
if __name__ == "__main__":
    import sqlite3

    # Setup in-memory database
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users VALUES ('admin', 'password123')")
    conn.commit()

    print("=== Insecure Login (Vulnerable) ===")
    try:
        result = insecure_login(cursor, "admin' --", "anything")
        if result:
            print("⚠️ Authentication bypassed! Insecure function returned:", result)
        else:
            print("No login (unexpected).")
    except Exception as e:
        print("Error:", e)

    print("\n=== Secure Login (Safe) ===")
    result = secure_login(cursor, "admin", "password123")
    if result:
        print("✅ Login successful:", result)
    else:
        print("❌ Login failed (as expected).")

    # Extra test: wrong password with secure login
    print("\n=== Secure Login with Wrong Password ===")
    result = secure_login(cursor, "admin", "wrongpass")
    if result:
        print("⚠️ Unexpected login success:", result)
    else:
        print("❌ Login failed (correct behavior).")

    conn.close()
