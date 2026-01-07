import uuid

TAGS = [
    "bug", "feature", "urgent", "customer-request",
    "tech-debt", "blocked", "experiment", "launch"
]

def generate_tags(conn):
    rows = [(str(uuid.uuid4()), tag) for tag in TAGS]
    conn.executemany("""
        INSERT INTO tags VALUES (?, ?)
    """, rows)
    return rows
