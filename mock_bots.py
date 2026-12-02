#!/usr/bin/env python3
"""
MOCK / TEST bots - LOCAL SIMULATION ONLY
These are NOT real Free Fire / Garena accounts.
They will NOT appear in the real game guild 3107862595.
Use only to test dashboard / VPS deployment locally.
Real bots: run wizard on your VPS (run_guild_3107862595.sh)
"""
import asyncio, aiohttp.web, os, sys, time, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import create_web_app, bot_state, WEB_PORT, WEB_HOST

GUILD = "3107862595"
MOCK_BOTS = [
    {"uid": "MOCK1001", "nickname": "zx24_mock_1001", "region": "BD", "level": 2, "exp": 48},
    {"uid": "MOCK1002", "nickname": "zx24_mock_1002", "region": "BD", "level": 2, "exp": 48},
    {"uid": "MOCK1003", "nickname": "zx24_mock_1003", "region": "BD", "level": 2, "exp": 48},
    {"uid": "MOCK1004", "nickname": "zx24_mock_1004", "region": "BD", "level": 2, "exp": 48},
]

def register_mock_bots():
    print(f"[MOCK] Registering {len(MOCK_BOTS)} LOCAL TEST bots for guild {GUILD} (NOT real Garena accounts)", flush=True)
    for i, b in enumerate(MOCK_BOTS):
        gid = f"squad_1"
        bot_state.register_account(
            uid=b["uid"], nickname=b["nickname"], region=b["region"],
            level=b["level"], exp=b["exp"], likes=0,
            auth_uid=b["uid"], group_id=gid, clan_id=GUILD,
        )
        bot_state.update_status(b["uid"], "ONLINE", 0)
        bot_state.log(f"[MOCK] {b['nickname']} ({b['uid']}) joined guild {GUILD} (local test only)", "success")
        print(f"  [MOCK ✔] {b['nickname']} UID:{b['uid']} Guild:{GUILD} Status:ONLINE", flush=True)

async def mock_simulator():
    """Simulate matches/exp locally - no Garena connection."""
    while True:
        await asyncio.sleep(15)
        for b in MOCK_BOTS:
            # random small exp gain, occasional match
            if random.random() < 0.4:
                bot_state.increment_match(b["uid"])
                bot_state.increment_match_started()
                bot_state.update_exp(b["uid"], bot_state.accounts[b["uid"]]["current_exp"] + random.randint(5, 20))
                bot_state.update_status(b["uid"], "IN_MATCH", 1)
                bot_state.log(f"[MOCK] {b['nickname']} finished a local test match (no real game)", "info")
            else:
                bot_state.update_status(b["uid"], "ONLINE", 0)
        # save mock accounts.json for inspection (clearly mock)
        try:
            with open("accounts.json", "w") as f:
                json.dump([{**b, "password": "MOCK_ONLY", "clan_id": GUILD, "mock": True} for b in MOCK_BOTS], f, indent=2)
        except Exception:
            pass

async def main():
    register_mock_bots()
    app = create_web_app()
    runner = aiohttp.web.AppRunner(app)
    await runner.setup()
    site = aiohttp.web.TCPSite(runner, WEB_HOST, WEB_PORT)
    await site.start()
    print(f"[MOCK] Web dashboard: http://{WEB_HOST}:{WEB_PORT}  /dashboard", flush=True)
    print("[MOCK] WARNING: These bots are local test only. Real Free Fire guild will still be empty until real accounts are created on VPS.", flush=True)
    asyncio.create_task(mock_simulator())
    while True:
        await asyncio.sleep(3600)

if __name__ == "__main__":
    asyncio.run(main())
