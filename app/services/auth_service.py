import httpx, redis, datetime
from scripts.login_playwright import run_upstox_login
from app.core.config import settings

class AuthService:
    def __init__(self):
        self.redis = redis.Redis(host=settings.REDIS_HOST, port=6379, decode_responses=True)

    async def get_token(self):
        # Check the fridge (Redis) for a token
        token = self.redis.get("upstox_token")
        if token:
            return token

        # Fridge is empty! Call the Robot.
        print("Token expired. Starting Auto-Login...")
        code = run_upstox_login()
        
        # Exchange code for real token
        async with httpx.AsyncClient() as client:
            res = await client.post("https://api.upstox.com/v2/login/authorization/token", data={
                "code": code, "client_id": settings.API_KEY, 
                "client_secret": settings.API_SECRET, "redirect_uri": settings.REDIRECT_URI,
                "grant_type": "authorization_code"
            })
            data = res.json()
            new_token = data.get("access_token")

            # Calculate time until 3:30 AM to set expiry
            now = datetime.datetime.now()
            target = now.replace(hour=3, minute=30, second=0)
            if now > target: target += datetime.timedelta(days=1)
            ttl = int((target - now).total_seconds())

            self.redis.set("upstox_token", new_token, ex=ttl)
            return new_token