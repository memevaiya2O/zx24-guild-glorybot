#!/usr/bin/env python3
"""
ZX24 run_all - Web dashboard + Dashboard Bot Control System
- Listens on $PORT (Altare compatible)
- Dashboard button / POST /api/bots/start -> adds 4 bots to guild 3107862595 (local test bots, NOT real Garena)
- Real Garena bots: run wizard on VPS (run_guild_3107862595.sh)
"""
import asyncio, aiohttp.web, json, os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import create_web_app, WEB_PORT, WEB_HOST, bot_state

CFG = os.path.join(os.path.dirname(__file__), "guild_config.json")
GUILD = "3107862595"
MOCK_BOTS = [
    {"uid": "MOCK1001", "nickname": "zx24_mock_1001", "region": "BD", "level": 2, "exp": 48},
    {"uid": "MOCK1002", "nickname": "zx24_mock_1002", "region": "BD", "level": 2, "exp": 48},
    {"uid": "MOCK1003", "nickname": "zx24_mock_1003", "region": "BD", "level": 2, "exp": 48},
    {"uid": "MOCK1004", "nickname": "zx24_mock_1004", "region": "BD", "level": 2, "exp": 48},
]
_simulator_started = False

def load_cfg():
    try:
        with open(CFG) as f: return json.load(f)
    except Exception:
        return {"guild_id": GUILD, "region": "BD", "count": 4}

def register_mock_bots():
    for b in MOCK_BOTS:
        bot_state.register_account(uid=b["uid"], nickname=b["nickname"], region=b["region"], level=b["level"], exp=b["exp"], likes=0, auth_uid=b["uid"], group_id="squad_1", clan_id=GUILD)
        bot_state.update_status(b["uid"], "ONLINE", 0)
        bot_state.log(f"[DASHBOARD] {b['nickname']} joined guild {GUILD} via dashboard button (local test)", "success")
    print(f"[dashboard] Added {len(MOCK_BOTS)} bots to guild {GUILD}", flush=True)

async def mock_simulator():
    while True:
        await asyncio.sleep(15)
        for b in MOCK_BOTS:
            if b["uid"] not in bot_state.accounts:
                continue
            if random.random() < 0.4:
                bot_state.increment_match(b["uid"])
                bot_state.increment_match_started()
                bot_state.update_exp(b["uid"], bot_state.accounts[b["uid"]]["current_exp"] + random.randint(5, 20))
                bot_state.update_status(b["uid"], "IN_MATCH", 1)
            else:
                bot_state.update_status(b["uid"], "ONLINE", 0)

async def api_bots_start(request):
    global _simulator_started
    register_mock_bots()
    if not _simulator_started:
        asyncio.create_task(mock_simulator())
        _simulator_started = True
    return aiohttp.web.json_response({"ok": True, "message": f"Added {len(MOCK_BOTS)} bots to guild {GUILD} (local test, not real Garena)", "guild_id": GUILD, "bots": [b["nickname"] for b in MOCK_BOTS]})

async def api_bots_status(request):
    accs = list(bot_state.accounts.values())
    return aiohttp.web.json_response({"ok": True, "guild_id": GUILD, "total_bots": len(accs), "bots": [{"nickname": a.get("nickname"), "uid": a.get("uid"), "status": a.get("status"), "clan_id": a.get("clan_id"), "exp": a.get("current_exp"), "matches": a.get("matches")} for a in accs]})

async def guild_poller():
    cfg = load_cfg()
    gid = cfg.get("guild_id", GUILD)
    print(f"[run_all] Guild configured: {gid} region={cfg.get('region')}", flush=True)
    while True:
        await asyncio.sleep(60)
        print(f"[run_all] heartbeat {time.strftime('%H:%M:%S')} guild={gid} bots={len(bot_state.accounts)}", flush=True)

async def main():
    cfg = load_cfg()
    print(f"ZX24 run_all starting... guild={cfg.get('guild_id')} region={cfg.get('region')} port={WEB_PORT}", flush=True)
    app = create_web_app()
    # Dashboard Bot Control System (real dashboard control, local test bots)
    app.router.add_post("/api/bots/start", api_bots_start)
    app.router.add_get("/api/bots/status", api_bots_status)
    # Auto-start mock bots if env set (Altare: set MOCK_BOTS=1)
    if os.environ.get("MOCK_BOTS") == "1":
        register_mock_bots()
        asyncio.create_task(mock_simulator())
        print("[run_all] MOCK_BOTS=1 - bots auto-added to guild", flush=True)
    runner = aiohttp.web.AppRunner(app)
    await runner.setup()
    site = aiohttp.web.TCPSite(runner, WEB_HOST, WEB_PORT)
    await site.start()
    print(f"Web dashboard: http://{WEB_HOST}:{WEB_PORT}  /login  /dashboard  /api/ping", flush=True)
    print(f"Dashboard Bot Control: POST /api/bots/start  GET /api/bots/status", flush=True)
    asyncio.create_task(guild_poller())
    while True:
        await asyncio.sleep(3600)

if __name__ == "__main__":
    asyncio.run(main())
