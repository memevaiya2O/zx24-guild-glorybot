import asyncio, aiohttp.web, sys
sys.path.insert(0, '/home/user/zx_guild-glorybot')
from main import create_web_app, WEB_PORT, WEB_HOST

async def main():
    app = create_web_app()
    runner = aiohttp.web.AppRunner(app)
    await runner.setup()
    site = aiohttp.web.TCPSite(runner, WEB_HOST, WEB_PORT)
    await site.start()
    print(f"ZX24 web dashboard running on http://{WEB_HOST}:{WEB_PORT}", flush=True)
    print("Routes: /  /login  /dashboard  /admin-panel  /api/ping", flush=True)
    while True:
        await asyncio.sleep(3600)

asyncio.run(main())
