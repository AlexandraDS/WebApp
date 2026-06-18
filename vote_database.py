
import sqlite3

DBFILE = "votes.db"

def create_db():
    conn = sqlite3.connect(DBFILE)
    cursor = conn.cursor()

    # Create table 
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS votes (
            candidate TEXT PRIMARY KEY,
            count INTEGER DEFAULT 0
        )
    """)

    # Insert candidates with count 0
    candidates = ["Alice", "White Rabbit", "Caterpillar", "Queen of Hearts"]
    for name in candidates:
        cursor.execute(
            "INSERT OR IGNORE INTO votes (candidate, count) VALUES (?, ?)",
            (name, 0)
        )

    conn.commit()
    conn.close()

def add_vote(candidate): #updates the vote count in the database.
    conn = sqlite3.connect(DBFILE)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE votes SET count = count + 1 WHERE candidate = ?",
        (candidate,)
    )
    conn.commit()
    conn.close()

def get_results():
    conn = sqlite3.connect(DBFILE)
    cursor = conn.cursor()
    cursor.execute("SELECT candidate, count FROM votes")
    results = cursor.fetchall()
    conn.close()
    return results
