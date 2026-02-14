# Angular + FastAPI Auth Demo

Full-stack authentication demo using Angular and FastAPI.

## Features

- Email / password login  
- Google OAuth login  
- Server-side Google token verification  
- Internal JWT issuance  
- Protected API endpoint (`401` on invalid/missing token)

---

## Architecture

### Authentication Flow

1. User signs in (Google or local).
2. Frontend sends credentials or Google ID token to backend.
3. Backend verifies Google token server-side.
4. Backend generates its own JWT.
5. JWT is required for protected routes.

The frontend never trusts the Google token directly.  
Authorization is handled via backend-issued JWT.

---

## API Endpoints

### Public

- `POST /login`
- `POST /auth/google`

### Protected

- `GET /quotes`

Required header:

Authorization: Bearer <JWT>


Returns 401 Unauthorized if the token is missing or invalid.

---

## Tech Stack

- Angular (standalone components, modern control flow)
- Bootstrap
- FastAPI
- Google Identity Services

---

## Screenshots Included

- Login page
- Logged-in state (with logout)
- Authorized request (`200 OK`)
- Unauthorized request (`401`)
- Swagger API documentation
- Database user table
