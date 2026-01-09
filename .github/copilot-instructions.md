# Copilot Instructions for disney-movies-service-1

## General Principles
- Follow OWASP Top 10 and Twelve-Factor App principles where applicable.
- When making architectural changes, explicitly reference the OWASP Top 10 and 12-Factor App principles in your design and documentation.
- Use clear, descriptive naming for all variables, functions, and components.
- Prefer early returns to reduce nesting and improve readability.
- Avoid nested promises; always use async/await for asynchronous code.
- Do not add new dependencies without explicit user approval.
- Documentation should be concise and precise. Only comment on non-obvious logic.
- Use secure defaults for all configurations and code (e.g., avoid exposing sensitive data, validate all inputs, use HTTPS by default).
- Use appropriate log levels: `info` for normal operations, `warn` for unexpected but handled issues, `error` for failures. Avoid logging sensitive data.

## Backend (Node.js + TypeScript + Express)
- Organize code by feature/module, separating routes, controllers, services, and models.
- Use TypeScript types and interfaces for all function signatures and data structures.
- Place tests in a `__tests__` folder next to the code under test. Use Jest for all backend tests.
- Validate all incoming data and sanitize outputs.
- Use environment variables for configuration (never hardcode secrets). Prefer ENV-based configuration in line with 12-Factor App principles.

## Frontend (React + Vite)
- Use functional React components only.
- Use React Query for all data fetching and caching.
- Organize components by feature, with a clear separation between UI, hooks, and utility functions.
- Place tests in a `__tests__` folder next to the component or hook under test. Use Jest for all frontend tests.
- Use TypeScript for all components, hooks, and utilities.
- Prefer concise, self-explanatory props and state names.
## Pull Request Expectations
- All pull requests must:
	- Include a clear description of the change and its purpose.
	- Reference any relevant OWASP Top 10 or 12-Factor App principles if the change impacts architecture or security.
	- Include or link to tests for new features or bug fixes.
	- Be reviewed by at least one other team member before merging.
	- Avoid introducing new dependencies unless explicitly approved.
	- Ensure documentation is updated as needed.

## Testing
- Write tests for all new features and bug fixes.
- Use descriptive test names and keep tests isolated and deterministic.
- Mock external dependencies and APIs in tests.

## Security & Best Practices
- Default to least privilege for permissions and access.
- Escape and validate all user input.
- Avoid exposing stack traces or internal errors to clients.
- Use HTTPS and secure cookies by default.

## Dependency Management
- Do not add or update dependencies without explicit user instruction.
- Prefer built-in or existing dependencies already in the project.

## Documentation
- Keep documentation up to date with code changes.
- Use comments only for complex or non-obvious logic.
- Prefer clear code over excessive comments.
