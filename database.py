import sqlite3

# Create database connection
def create_connection():
    conn = sqlite3.connect("chatlogs.db")
    return conn

# Create table if it doesn't exist
def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT NOT NULL,
            bot_response TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Save chat message
def save_chat(user_message, bot_response):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO chats (user_message, bot_response)
        VALUES (?, ?)
    ''', (user_message, bot_response))
    conn.commit()
    conn.close()
