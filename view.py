import sqlite3

def view_chat_logs():
    conn = sqlite3.connect("chatlogs.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM chats ORDER BY timestamp DESC")

    rows = cursor.fetchall()
    for row in rows:
        print(f"User: {row[1]}")
        print(f"Bot : {row[2]}")
        print(f"Time: {row[3]}")
        print("-" * 40)

    conn.close()

if __name__ == "__main__":
    view_chat_logs()
