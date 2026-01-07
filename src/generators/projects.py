import uuid
import random
from faker import Faker

fake = Faker()

PROJECT_TYPES = ["Engineering Sprint", "Marketing Campaign", "Operations"]

def generate_projects(conn, teams):
    projects = []
    for team_id in teams:
        for _ in range(random.randint(3, 8)):
            pid = str(uuid.uuid4())
            ptype = random.choice(PROJECT_TYPES)
            name = f"{ptype} – {fake.bs().title()}"
            projects.append((pid, team_id, name, ptype, fake.date_this_year(), None))

    conn.executemany("""
        INSERT INTO projects VALUES (?, ?, ?, ?, ?, ?)
    """, projects)
