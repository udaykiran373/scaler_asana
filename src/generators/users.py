from faker import Faker
import uuid
import random

fake = Faker()

def generate_users(conn, org_id, n=7500):
    users = []
    for _ in range(n):
        uid = str(uuid.uuid4())
        name = fake.name()
        email = f"{uid[:8]}@company.com"
        role = random.choice(["IC", "Manager", "Director"])
        users.append((uid, org_id, name, email, role, fake.date_time_this_year()))

    conn.executemany("""
        INSERT INTO users VALUES (?, ?, ?, ?, ?, ?)
    """, users)
