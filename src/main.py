from db import get_connection
from generators.organizations import generate_organization
from generators.teams import generate_teams
from generators.users import generate_users
from generators.team_memberships import generate_team_memberships
from generators.projects import generate_projects
from generators.sections import generate_sections
from generators.tasks import generate_tasks
from generators.tags import generate_tags
from generators.task_tags import generate_task_tags
from generators.custom_fields import generate_custom_fields
from generators.comments import generate_comments

import os

DB_PATH = "output/asana_simulation.sqlite"

def initialize_database(conn):
    with open("schema.sql", "r") as f:
        schema = f.read()
    conn.executescript(schema)

def main():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = get_connection(DB_PATH)
    initialize_database(conn)

    org_id = generate_organization(conn)
    teams = generate_teams(conn, org_id)

    generate_users(conn, org_id, 7500)
    users = [r[0] for r in conn.execute("SELECT user_id FROM users").fetchall()]

    generate_team_memberships(conn, teams, users)

    generate_custom_fields(conn, org_id)
    generate_tags(conn)

    generate_projects(conn, teams)
    projects = [r[0] for r in conn.execute("SELECT project_id FROM projects").fetchall()]

    sections = generate_sections(conn, projects)

    generate_tasks(conn, [(p, s[0]) for p in projects for s in sections[:1]], users)
    tasks = [r[0] for r in conn.execute("SELECT task_id FROM tasks").fetchall()]

    tag_ids = [r[0] for r in conn.execute("SELECT tag_id FROM tags").fetchall()]
    generate_task_tags(conn, tasks, tag_ids)

    generate_comments(conn, tasks, users)

    conn.commit()
    conn.close()

    print("Asana simulation database created successfully.")

if __name__ == "__main__":
    main()
