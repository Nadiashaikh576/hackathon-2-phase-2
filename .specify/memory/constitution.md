<!--
Sync Impact Report:
Version change: 1.0.0 → 1.1.0
Modified principles: None (new constitution based on provided principles)
Added sections: All sections (new constitution)
Removed sections: None (new constitution)
Templates requiring updates: ✅ .specify/templates/plan-template.md, ✅ .specify/templates/spec-template.md, ✅ .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# Todo Full-Stack Web Application Constitution

## Core Principles

### Security-First Authentication Design
All authentication mechanisms must prioritize security above convenience. Security controls must be implemented at every layer of the application, with defense-in-depth strategies employed throughout the system. This means that security considerations drive design decisions rather than being added as an afterthought.

### Clear Separation Between Frontend Auth and Backend Verification
Frontend authentication and backend verification must remain completely separate concerns. The frontend handles user interface aspects of authentication, while the backend independently verifies all requests using JWT tokens without trusting frontend-provided user identities. This prevents security bypasses where malicious clients could send fake user IDs.

### Stateless Authorization Using JWT Tokens
Authorization must be implemented using stateless JWT tokens. No server-side session storage should be used for authentication purposes. All authorization decisions must be based on verified JWT claims. This enables horizontal scaling and reduces server-side state management complexity.

### Strict User Isolation for All Protected Resources
Each user can only access their own resources. Resource ownership must be validated on every request to protected endpoints. No user should be able to access or modify another user's data under any circumstances. This is enforced through backend validation of resource ownership against the authenticated user's identity.

### JWT-Based Identity Verification
User identity must be derived solely from verified JWT payload. Backend services must never trust user IDs or identity information provided by the frontend without first validating the associated JWT token. This ensures that authentication cannot be bypassed by sending forged user IDs from the client side.

## Additional Constraints

### Authentication Standards
All authentication must use Better Auth on the frontend. JWT tokens must be used for backend authorization with signature verification using a shared secret. All protected API requests must include Authorization: Bearer <token> header. This creates a consistent authentication flow across the application.

### Security Constraints
Backend must not trust frontend user IDs without JWT verification. Passwords must never be stored or transmitted in plain text. JWT expiration must be enforced. Environment variable BETTER_AUTH_SECRET must be used consistently. Requests without valid JWT must return 401 Unauthorized. These constraints prevent common authentication vulnerabilities.

### Technology Stack Requirements
Frontend: Next.js 16+ (App Router). Authentication: Better Auth (JWT enabled). Backend: FastAPI (Python). Token format: JWT (HS256 or equivalent). Spec-driven development using Claude Code + Spec-Kit Plus. These technologies provide the foundation for implementing secure authentication and user isolation.

## Success Criteria

### Functional Requirements
Users can sign up and sign in successfully. JWT tokens are issued and verified correctly. Backend identifies user solely from JWT. Unauthorized requests are blocked. User isolation is enforced on all endpoints. These criteria ensure the authentication system functions as intended.

### Security Requirements
Each user can only access their own tasks. Task ownership must be validated on every request. Token tampering must result in immediate rejection. No shared database sessions between frontend and backend. These requirements ensure the security model is properly implemented.

## Governance

All code changes must comply with these constitutional principles. Any deviation from these principles must be documented with clear justification. Amendments to this constitution require explicit approval and must follow the established versioning policy. This ensures the security-first approach remains central to all development decisions.

**Version**: 1.1.0 | **Ratified**: 2026-01-15 | **Last Amended**: 2026-01-15
