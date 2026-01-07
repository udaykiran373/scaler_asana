import random

def generate_task_tags(conn, task_ids, tag_ids):
    rows = []
    for tid in task_ids:
        if random.random() < 0.4:
            for tag in random.sample(tag_ids, random.randint(1, 2)):
                rows.append((tid, tag))

    conn.executemany("""
        INSERT OR IGNORE INTO task_tags VALUES (?, ?)
    """, rows)
