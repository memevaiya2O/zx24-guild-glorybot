#!/usr/bin/env python3
"""
Fixed combined runner: Web dashboard (20000) + Bot autoload together.
Reads guild_config.json, logs guild status, handles missing accounts gracefully.
Usage: python3 run_all.py [--monitor]
"""
import asyncio, aiohttp.web, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import create_web_app, WEB_PORT, WEB_HOST

CFG = os.path.join(os.path.dirname(__file__), "guild_config.json")
def load_cfg():
    try:
        with open(CFG) as f: return json.load(f)
    except Exception:
        return {"guild_id": "3107862595", "region": "BD", "count": 4}

async def guild_poller():
    cfg = load_cfg()
    gid = cfg.get("guild_id", "3107862595")
    print(f"[run_all] Guild configured: {gid} region={cfg.get('region')}", flush=True)
    while True:
        await asyncio.sleep(60)
        # guild info is fetched via web API by monitor.py; here just heartbeat
        print(f"[run_all] heartbeat {time.strftime('%H:%M:%S')} guild={gid} accounts.json={'yes' if os.path.exists('accounts.json') else 'no'}", flush=True)

async def main():
    cfg = load_cfg()
    print(f"ZX24 run_all starting... guild={cfg.get('guild_id')} region={cfg.get('region')} count={cfg.get('count')}", flush=True)
    if not os.path.exists("accounts.json"):
        print("[run_all] WARNING: accounts.json missing - no players will join guild until accounts are created (wizard mode).", flush=True)
        print("[run_all] To create accounts on your own machine: printf '1\\n1\\n3107862595\\n' | python3 main.py", flush=True)
    app = create_web_app()
    runner = aiohttp.web.AppRunner(app)
    await runner.setup()
    site = aiohttp.web.TCPSite(runner, WEB_HOST, WEB_PORT)
    await site.start()
    print(f"Web dashboard: http://{WEB_HOST}:{WEB_PORT}  /login  /dashboard  /api/ping", flush=True)
    asyncio.create_task(guild_poller())
    while True:
        await asyncio.sleep(3600)

if __name__ == "__main__":
    asyncio.run(main())
