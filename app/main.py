from litestar import Litestar, get, Provide
from app.services.auth_service import AuthService

@get("/token")
async def get_token_endpoint(service: AuthService) -> dict:
    token = await service.get_token()
    return {"access_token": token}

app = Litestar(
    route_handlers=[get_token_endpoint],
    dependencies={"service": Provide(AuthService)}
)
