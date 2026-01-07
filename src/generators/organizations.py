import uuid
from datetime import datetime

def generate_organization(conn):
    org_id = str(uuid.uuid4())
    conn.execute("""
        INSERT INTO organizations (org_id, name, domain, created_at)
        VALUES (?, ?, ?, ?)
    """, (
        org_id,
        "Acme Cloud Technologies",
        "acmecloud.com",
        datetime.now()
    ))
    return org_id
