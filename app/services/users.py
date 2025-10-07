from __future__ import annotations
import uuid
from datetime import datetime
from typing import Dict, Optional

class UserStore:
    def __init__(self) -> None:
        self._data: Dict[str, Dict] = {}
        self._email_index: Dict[str, str] = {}

    def create_user(self, email: str, password: str, full_name: Optional[str] = None) -> Dict:
        user_id = str(uuid.uuid4())
        doc = {
            "id": user_id,
            "email": email,
            "password": password,  # DO NOT DO THIS IN PRODUCTION; for demo only.
            "full_name": full_name,
            "created_at": datetime.utcnow(),
        }
        self._data[user_id] = doc
        self._email_index[email.lower()] = user_id
        return doc

    def get_user(self, user_id: str) -> Optional[Dict]:
        return self._data.get(user_id)

    def find_by_email(self, email: str) -> Optional[Dict]:
        uid = self._email_index.get(email.lower())
        return self._data.get(uid) if uid else None
