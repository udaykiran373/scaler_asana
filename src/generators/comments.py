import uuid
import random
from faker import Faker

fake = Faker()

def generate_comments(conn, tasks, users):
    rows = []
    for task_id in tasks:
        for _ in range(random.randint(0, 4)):
            rows.append((
                str(uuid.uuid4()),
                task_id,
                random.choice(users),
                fake.sentence(nb_words=12),
                fake.date_time_this_year()
            ))

    conn.executemany("""
        INSERT INTO comments VALUES (?, ?, ?, ?, ?)
    """, rows)
