from fastapi import FastAPI
from routers import salesforce, salesforce_oauth # Ensure these point to the /routers/ folder

app = FastAPI(title="Salesforce Lead API", version="1.0.0")

app.include_router(salesforce.router)
app.include_router(salesforce_oauth.router)


@app.get("/")
async def root():
    return {"message": "Salesforce CRM Lead API running"}
