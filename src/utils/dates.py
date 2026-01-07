import random
from datetime import datetime, timedelta

def random_past_date(days=180):
    return datetime.now() - timedelta(days=random.randint(0, days))

def random_due_date():
    r = random.random()
    if r < 0.10:
        return None
    elif r < 0.35:
        return datetime.now().date() + timedelta(days=random.randint(1, 7))
    elif r < 0.75:
        return datetime.now().date() + timedelta(days=random.randint(8, 30))
    else:
        return datetime.now().date() + timedelta(days=random.randint(31, 90))
