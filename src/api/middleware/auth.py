from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer(auto_error=False)


async def verify_token(request: Request, credentials: HTTPAuthorizationCredentials = security):
    if credentials:
        token = credentials.credentials
        if not token.startswith("sk-"):
            raise HTTPException(status_code=403, detail="Invalid API key")
    return credentials
