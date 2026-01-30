---
id: 1
title: "Update project constitution for Todo app"
stage: constitution
date_iso: 2026-01-15
surface: agent
model: claude-sonnet-4
feature: "Todo Full-Stack Web Application"
branch: "main"
user: "Dell"
command: "/sp.constitution"
labels: ["constitution", "authentication", "security", "jwt", "better-auth"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
  - ".specify/templates/plan-template.md"
  - ".specify/templates/spec-template.md"
  - ".specify/templates/tasks-template.md"
  - "history/prompts/constitution/1-update-project-constitution.constitution.prompt.md"
tests_yaml: []
---

# Update project constitution for Todo app

## User Input

```
$ARGUMENTS
```

Project: Todo Full-Stack Web Application – Spec 1 (Authentication & User Isolation)

Core principles:
- Security-first authentication design
- Clear separation between frontend auth and backend verification
- Stateless authorization using JWT tokens
- Strict user isolation for all protected resources

Key standards:
- All authentication must use Better Auth on the frontend
- JWT tokens must be used for backend authorization
- JWT signature must be verified using a shared secret
- All protected API requests must include Authorization: Bearer <token>
- User identity must be derived only from verified JWT payload

Constraints:
- Backend must not trust frontend user IDs without JWT verification
- Passwords must never be stored or transmitted in plain text
- JWT expiration must be enforced
- Environment variable BETTER_AUTH_SECRET must be used consistently
- Requests without valid JWT must return 401 Unauthorized

Security requirements:
- Each user can only access their own tasks
- Task ownership must be validated on every request
- Token tampering must result in immediate rejection
- No shared database sessions between frontend and backend

Technology constraints:
- Frontend: Next.js 16+ (App Router)
- Authentication: Better Auth (JWT enabled)
- Backend: FastAPI (Python)
- Token format: JWT (HS256 or equivalent)
- Spec-driven development using Claude Code + Spec-Kit Plus

Success criteria:
- Users can sign up and sign in successfully
- JWT tokens are issued and verified correctly
- Backend identifies user solely from JWT
- Unauthorized requests are blocked
- User isolation is enforced on all endpoints

## Response Summary

Updated the project constitution at `.specify/memory/constitution.md` to reflect the security-first authentication design principles for the Todo Full-Stack Web Application. The new constitution includes five core principles:

1. Security-First Authentication Design
2. Clear Separation Between Frontend Auth and Backend Verification
3. Stateless Authorization Using JWT Tokens
4. Strict User Isolation for All Protected Resources
5. JWT-Based Identity Verification

Additionally, the constitution defines constraints around authentication standards, security requirements, and technology stack requirements. The version was updated from 1.0.0 to 1.1.0 to reflect these additions.

Consistency propagation was performed across dependent templates:
- Updated `.specify/templates/plan-template.md` to include specific checks for the new principles
- Updated `.specify/templates/spec-template.md` to include security-focused functional requirements
- Updated `.specify/templates/tasks-template.md` to include authentication and security-focused foundational tasks

## Outcome

The project constitution has been successfully updated to reflect the security-first approach for the Todo application, with all dependent templates updated to align with these principles. The new constitution enforces strict security requirements and user isolation, which will guide all future development decisions for this project.
