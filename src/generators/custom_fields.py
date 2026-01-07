import uuid

CUSTOM_FIELDS = [
    ("Priority", "enum"),
    ("Effort", "number"),
    ("Status", "enum"),
    ("Sprint", "text")
]

def generate_custom_fields(conn, org_id):
    rows = []
    for name, ftype in CUSTOM_FIELDS:
        rows.append((
            str(uuid.uuid4()),
            org_id,
            name,
            ftype
        ))

    conn.executemany("""
        INSERT INTO custom_fields VALUES (?, ?, ?, ?)
    """, rows)

    return rows
