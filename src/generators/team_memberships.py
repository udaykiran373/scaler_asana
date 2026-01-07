import random

def generate_team_memberships(conn, teams, users):
    rows = []
    for user_id in users:
        assigned = random.sample(teams, random.randint(1, 2))
        for team_id in assigned:
            rows.append((team_id, user_id))

    conn.executemany("""
        INSERT OR IGNORE INTO team_memberships VALUES (?, ?)
    """, rows)
