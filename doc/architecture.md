# Architecture Overview

## Overview

The Disney Movies Service consists of a Node.js + TypeScript + Express backend and a React + Vite frontend. The backend exposes a RESTful API for managing Disney movies, while the frontend provides a modern UI for users to interact with the service.

## Data Flow

1. The React UI sends HTTP requests (using React Query) to the Express API.
2. The Express API handles requests, validates input, and interacts with an in-memory data store (JavaScript/TypeScript object or array).
3. Responses are sent back to the frontend, which updates the UI accordingly.

```
+-------------+        HTTP        +-------------+        In-Memory        +-----------------+
|  React UI   | <----------------> | Express API | <--------------------> | Data Store      |
| (Vite/TS)   |                    | (Node/TS)   |                        | (JS/TS Object)  |
+-------------+                    +-------------+                        +-----------------+
```

## Assumptions
- The backend currently uses an in-memory data store (no persistent database).
- All data is lost on server restart.
- The architecture is designed to easily swap in a persistent store (e.g., Postgres) in the future.
- API endpoints and data validation are structured to support future scaling and security enhancements.

## 12-Factor App Alignment
- **Config:** All configuration (e.g., ports, secrets) is managed via environment variables, not hardcoded.
- **Logging:** Uses standard output for logs, with clear log levels (info, warn, error).
- **Statelessness:** Each API request is independent; no session state is stored on the server.
- **Backing Services:** The in-memory store is a placeholder; the design allows for easy integration of external backing services (databases, caches, etc.).

## Future Enhancements
- Add persistent storage (Postgres or similar) for production use.
- Implement authentication and authorization.
- Add API rate limiting and monitoring.

---

This architecture supports rapid development, clear separation of concerns, and easy future scaling while following modern best practices.
