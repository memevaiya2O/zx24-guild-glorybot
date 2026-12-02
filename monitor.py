#!/usr/bin/env python3
"""Fixed 5-minute monitor - no bash escaping bugs."""
import urllib.request, json, time, os, sys
BASE = "http://127.0.0.1:20000"
GUILD = "3107862595"
LOG = os.path.join(os.path.dirname(__file__), "monitor.log")

def get(path):
    try:
        with urllib.request.urlopen(BASE + path, timeout=5) as r:
            return json.loads(r.read().decode())
    except Exception as e:
        return {"error": str(e)}

def log(msg):
    print(msg, flush=True)
    with open(LOG, "a") as f:
        f.write(msg + "\n")

if __name__ == "__main__":
    checks = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    interval = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    log(f"=== ZX24 MONITOR (fixed) - Guild {GUILD} - BD ===")
    log(f"Started: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}")
    for i in range(1, checks + 1):
        log("")
        log(f"--- Check {i}/{checks} at {time.strftime('%H:%M:%S UTC', time.gmtime())} ---")
        ping = get("/api/ping")
        log(f"Ping: {ping}")
        g = get(f"/api/clan/info?clan_id={GUILD}&region=BD")
        log(f"Guild: {g.get('clan_id')} | {g.get('clan_name')} | members={g.get('member_count')} | total_glory={g.get('total_glory')} | weekly={g.get('weekly_glory')} | gained={g.get('total_gained')}")
        if g.get("member_count") == 0:
            log("  -> No players yet: accounts.json missing / no token (expected until accounts are created)")
        s = get("/api/stats")
        log(f"Stats: accounts={s.get('total_accounts')} online={s.get('total_online')} matches={s.get('total_matches')} glory={s.get('total_glory')} uptime={s.get('uptime')}s")
        log(f"Files: accounts.json={'yes' if os.path.exists('accounts.json') else 'no'}")
        if i < checks:
            time.sleep(interval)
    log(f"=== Monitor complete {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())} ===")
