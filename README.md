# Disney Movies Service

A secure, modular Node.js + TypeScript + Express backend for managing Disney movies, with a modern React + Vite frontend. This project demonstrates best practices in API design, security, and frontend development.

---

## Features
- RESTful API for Disney movies (CRUD)
- React frontend with React Query for data fetching
- TypeScript throughout (backend & frontend)
- Secure defaults, input validation, and clear code structure

---

## Quick Start

### Backend
```bash
cd backend
npm install
npm run dev         # Start development server
npm test            # Run backend tests
```

### Frontend
```bash
cd frontend
npm install
npm run dev         # Start Vite dev server
npm test            # Run frontend tests
```

---

## API Endpoints

### Get all movies
```bash
curl http://localhost:3000/api/movies
```

### Get a movie by ID
```bash
curl http://localhost:3000/api/movies/123
```

### Add a new movie
```bash
curl -X POST http://localhost:3000/api/movies \
	-H "Content-Type: application/json" \
	-d '{"title": "Encanto", "year": 2021}'
```

### Update a movie
```bash
curl -X PUT http://localhost:3000/api/movies/123 \
	-H "Content-Type: application/json" \
	-d '{"title": "Moana", "year": 2016}'
```

### Delete a movie
```bash
curl -X DELETE http://localhost:3000/api/movies/123
```

---

## Security & Design
- Follows [OWASP Top 10](https://owasp.org/www-project-top-ten/) for secure defaults, input validation, and error handling.
- Uses [Twelve-Factor App](https://12factor.net/) principles: ENV-based config, stateless processes, and clear separation of concerns.
- No secrets in code; all configuration via environment variables.
- All code uses clear naming, early returns, and async/await (no nested promises).

---

## Contributing
Pull requests are welcome! Please ensure your changes follow the security and code style guidelines described above.

---

## License
MIT
