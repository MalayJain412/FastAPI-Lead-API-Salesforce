# Copilot Instructions for FastAPI-Lead-API-Salesforce

## Project Overview
FastAPI REST API that integrates with Salesforce to manage Leads via OAuth 2.0 refresh token flow. The API provides CRUD operations and summary analytics for Salesforce Lead objects.

## Architecture

### Layered Structure (follow this pattern for new features)
```
routers/       → API endpoints (thin controllers, use Pydantic models for validation)
services/      → Business logic layer (static methods, orchestrates connectors)
connectors/    → External API integrations (Salesforce HTTP calls via httpx)
models/        → Pydantic models (request/response validation)
core/          → Configuration (env-based settings singleton)
```

### Data Flow
`Router` → `Service` → `Connector` → Salesforce API

Example: `routers/salesforce.py` calls `SalesforceService` which calls `connectors/salesforce.py`

## Key Patterns

### Salesforce Authentication
- Uses **refresh token flow** (not session-based OAuth)
- Token refresh happens per-request in `connectors/salesforce_auth.py:get_salesforce_token()`
- All SF credentials loaded from `.env` via `core/config.py:settings`

### Adding New Salesforce Endpoints
1. Add connector function in `connectors/salesforce.py` using `get_headers()` pattern:
   ```python
   async def new_operation():
       headers = await get_headers()
       async with httpx.AsyncClient() as client:
           res = await client.get(f"{settings.SF_API_BASE}/...", headers=headers)
           res.raise_for_status()
           return res.json()
   ```
2. Wrap in `services/salesforce_service.py` as static method
3. Expose via router in `routers/salesforce.py`

### Pydantic Models
- Field names **must match Salesforce API field names** (PascalCase: `FirstName`, `LastName`, `Company`)
- Use `Optional` for nullable fields, `EmailStr` for email validation
- Always use `.dict(exclude_unset=True)` when converting to payload

### HTTP Response Handling
- Salesforce returns `204 No Content` for successful PATCH/DELETE (not JSON)
- Check `res.status_code == 204` before calling `res.json()`

## Environment Setup
Required `.env` variables (see `core/config.py`):
```
SF_CLIENT_ID, SF_CLIENT_SECRET, SF_REDIRECT_URI
SF_AUTH_URL, SF_TOKEN_URL, SF_API_BASE
SF_REFRESH_TOKEN  # Obtain via /salesforce/oauth/callback
```

## Running the Project
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## API Routes
- `GET /salesforce/leads` - List all leads
- `POST /salesforce/leads` - Create lead
- `PATCH /salesforce/leads/{id}` - Update lead
- `DELETE /salesforce/leads/{id}` - Delete lead
- `GET /salesforce/leads/summary` - Lead count by status
- `GET /salesforce/oauth/url` - Get Salesforce login URL
- `GET /salesforce/oauth/callback` - OAuth callback (returns refresh token)
