---
name: auth-skill
description: Handle secure user authentication including signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Auth Skill

## Instructions

1. **User Signup**
   - Validate user input (email, password, required fields)
   - Hash passwords securely before storage
   - Prevent duplicate user registrations

2. **User Signin**
   - Verify user credentials securely
   - Compare hashed passwords
   - Handle invalid login attempts safely

3. **Password Hashing**
   - Use industry-standard hashing algorithms (e.g., bcrypt)
   - Never store or log plain-text passwords
   - Enforce strong password policies

4. **JWT Tokens**
   - Generate JWT access tokens after successful authentication
   - Verify JWT tokens for protected routes
   - Handle token expiration and renewal
   - Support refresh tokens if required

5. **Better Auth Integration**
   - Integrate Better Auth or equivalent authentication services
   - Ensure compatibility with backend and frontend auth flows
   - Manage session and token lifecycle securely

## Best Practices
- Follow security best practices for authentication
- Always validate and sanitize user input
- Keep authentication logic modular and reusable
- Return clear but secure error messages
- Protect sensitive routes using auth middleware
- Use HTTPS and secure environment variables for secrets

## Example Structure
```python
# Signup
hashed_password = hash_password(user.password)
create_user(email=user.email, password=hashed_password)

# Signin
if verify_password(input_password, stored_password):
    token = generate_jwt(user_id)

# Protected Route
verify_jwt(token)
