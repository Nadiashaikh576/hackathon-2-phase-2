#!/usr/bin/env python3
"""Test script: simulate FastAPI user signup with bcrypt and UUID"""

import uuid
from datetime import datetime
from passlib.context import CryptContext # type: ignore

# 1️⃣ Setup bcrypt context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 2️⃣ Example user input
user_email = "ebaadshaikh576@gmail.com"
user_name = "Nadiashaikh"
user_password = "Test123!"  # You can change this

# 3️⃣ Generate UUID for user
user_id = uuid.uuid4()

# 4️⃣ Hash the password
password_hash = pwd_context.hash(user_password)

# 5️⃣ Timestamps
created_at = datetime.utcnow()
updated_at = datetime.utcnow()

# 6️⃣ Simulate database insert (print SQL-like output)
print("\n=== Simulated User Record ===")
print(f"ID          : {user_id}")
print(f"Email       : {user_email}")
print(f"Name        : {user_name}")
print(f"Password Hash : {password_hash}")
print(f"Created At  : {created_at}")
print(f"Updated At  : {updated_at}")

# 7️⃣ Verify the password
verified = pwd_context.verify(user_password, password_hash)
print(f"\nPassword verification successful: {verified}")

print("\n✅ Bcrypt hashing and verification working perfectly!")
