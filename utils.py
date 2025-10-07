import re
from fastapi import HTTPException, status

def validate_email_format(email: str) -> None:
    # Basic regex for RFC 5322 email validation
    regex = r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)"
    if not re.match(regex, email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid email format"
        )
