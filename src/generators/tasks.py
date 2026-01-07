import uuid
import random
from faker import Faker
from utils.dates import random_due_date

fake = Faker()

def generate_tasks(conn, projects, users):
    tasks = []
    for project_id, section_id in projects:
        for _ in range(random.randint(100, 300)):
            tid = str(uuid.uuid4())
            completed = random.random() < 0.65
            tasks.append((
                tid,
                project_id,
                section_id,
                None,
                fake.sentence(nb_words=6),
                fake.paragraph(),
                random.choice(users),
                random_due_date(),
                completed,
                fake.date_time_this_year(),
                fake.date_time_this_year() if completed else None
            ))

    conn.executemany("""
        INSERT INTO tasks VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, tasks)
