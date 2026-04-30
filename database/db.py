import sqlite3

conn = sqlite3.connect("tickets.db", check_same_thread=False)
cursor = conn.cursor()

# Users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT,
    role TEXT
)
""")

# Tickets table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    category TEXT,
    priority TEXT,
    status TEXT DEFAULT 'Open'
)
""")

# Default users
cursor.execute("INSERT OR IGNORE INTO users (id, username, password, role) VALUES (1, 'admin', 'admin', 'admin')")
cursor.execute("INSERT OR IGNORE INTO users (id, username, password, role) VALUES (2, 'user', 'user', 'user')")

# Sample tickets
cursor.execute("""
INSERT OR IGNORE INTO tickets (id, title, category, priority, status) VALUES
(1, 'Internet not working', 'Network', 'High', 'Open'),
(2, 'Laptop overheating', 'Hardware', 'Medium', 'In Progress'),
(3, 'Software installation required', 'Software', 'Low', 'Closed'),
(4, 'Printer not responding', 'Hardware', 'Medium', 'Open'),
(5, 'VPN connection issue', 'Network', 'High', 'In Progress')
""")

conn.commit()

# ✅ REQUIRED FUNCTIONS

def get_user(username, password):
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    return cursor.fetchone()

def create_ticket(title, category, priority):
    cursor.execute("INSERT INTO tickets (title, category, priority) VALUES (?, ?, ?)",
                   (title, category, priority))
    conn.commit()

def get_tickets():
    cursor.execute("SELECT * FROM tickets")
    return cursor.fetchall()

def update_status(ticket_id, status):
    cursor.execute("UPDATE tickets SET status=? WHERE id=?", (status, ticket_id))
    conn.commit()