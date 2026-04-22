# app/controller.py
from litestar import Controller, get, Provide
from app.service import UpstoxAuthService

class AuthController(Controller):
    path = "/auth"
    dependencies = {"service": Provide(UpstoxAuthService)}

    @get("/token")
    async def get_token(self, service: UpstoxAuthService) -> dict:
        # This will automatically decide to return from Redis 
        # OR launch Playwright if it's past 3:30 AM.
        token = await service.get_valid_token()
        return {"access_token": token}
    