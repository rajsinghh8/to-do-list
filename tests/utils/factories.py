from dotenv import load_dotenv
load_dotenv('.env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9', override=True)

from datetime import date, timedelta
from typing import Dict


def user_payload(email: str = "user@example.com", password: str = "password123") -> Dict:
    return {"email": email, "password": password}


def todo_payload(title: str = "Test todo", description: str = "Details") -> Dict:
    return {
        "title": title,
        "description": description,
        "priority": 3,
        "due_date": (date.today() + timedelta(days=1)).isoformat(),
    }
