# Autonomous Software Engineer

A full-stack requirements-to-code workspace. The React client accepts a product brief and the FastAPI backend generates:

- requirement analysis
- Mermaid system flow
- PostgreSQL schema
- REST API blueprint
- starter FastAPI router code

## Run backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

## Run frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend expects the API at `http://127.0.0.1:8000`. Override it with `VITE_API_URL`.
