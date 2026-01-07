import uuid
from datetime import datetime

TEAM_FUNCTIONS = {
    "Engineering": 35,
    "Marketing": 15,
    "Sales": 10,
    "Customer Success": 10,
    "Operations": 10,
    "Finance": 5,
    "HR": 5
}

def generate_teams(conn, org_id):
    teams = []
    for function, count in TEAM_FUNCTIONS.items():
        for i in range(count):
            team_id = str(uuid.uuid4())
            teams.append((
                team_id,
                org_id,
                f"{function} Team {i+1}",
                function,
                datetime.now()
            ))

    conn.executemany("""
        INSERT INTO teams VALUES (?, ?, ?, ?, ?)
    """, teams)

    return [t[0] for t in teams]
