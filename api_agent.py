
def generate_api(requirement, analysis):
    resources = "\n".join(
        f"""### {entity.title()} Records
- `GET /api/{entity}` list records with filters and pagination
- `POST /api/{entity}` create a validated record
- `GET /api/{entity}/{{id}}` fetch one record
- `PATCH /api/{entity}/{{id}}` update status or metadata
- `DELETE /api/{entity}/{{id}}` archive a record"""
        for entity in analysis["entities"]
    )
    return f"""# REST API Blueprint

## Platform
- `GET /health` service health check
- `POST /auth/login` authenticate user
- `GET /me` current user profile
- `GET /api/workspaces` list accessible workspaces
- `POST /api/workspaces` create workspace

{resources}

## Operational
- `GET /api/audit-events` admin audit trail
- `GET /api/reports/summary` dashboard metrics

All write endpoints should return `400` for validation errors, `401` for missing auth, `403` for unauthorized roles, and `409` for conflicting updates."""
