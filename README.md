# ⚡ ZX24 BR Rank Glory — Premium Web Dashboard

**Guild:** `3107862595` · **Region:** BD · **Version:** OB55 · **Glory:** 387

Free Fire BR Rank Glory bot + Premium Web Dashboard (aiohttp).

## 🚀 VPS-এ Easy Run (1 minute)

```bash
git clone https://github.com/memevaiya2O/zx24-guild-glorybot.git
cd zx_guild-glorybot
pip install -r requirements.txt
chmod +x run_guild_3107862595.sh
./run_guild_3107862595.sh
```

এটাই যথেষ্ট — wizard অটো চলবে:
`1 (4 accounts) → 1 (BD) → 3107862595 (guild)`

তারপর অ্যাকাউন্ট তৈরি → গিল্ড জয়েন → BR Bot লঞ্চ হবে।

## 🌐 Web Dashboard

```bash
python3 run_all.py
# http://<VPS-IP>:20000/login
# http://<VPS-IP>:20000/dashboard
# http://<VPS-IP>:20000/admin-panel  (password: ZX24, env ADMIN_PASSWORD দিয়ে বদলাও)
```

Routes: `/`, `/login`, `/dashboard`, `/admin-panel`, `/api/ping`, `/api/stats`, `/api/clan/info?clan_id=3107862595&region=BD`

## 📊 Monitor (5 min check)

```bash
python3 monitor.py 5 60
```

## 📁 Files
- `main.py` — entry point, web app (`create_web_app`), wizard
- `br_engine.py` — BR match engine
- `guest_generator.py` — guest account generator
- `templates/*.html` — Premium web UI (login/dashboard/admin)
- `run_all.py` — web + guild config runner
- `run_guild_3107862595.sh` — one-command guild run
- `guild_config.json` — guild 3107862595, BD, 4
- `accounts.json.example` — format example (real accounts wizard বানাবে)

## ⚠️ সতর্কতা
Garena ToS অনুযায়ী বট/অটোমেশন — অ্যাকাউন্ট/IP ব্যান হতে পারে, নিজ দায়িত্বে চালাও।
OB55 + DataDome cookie পুরনো হতে পারে, কাজ না করলে আপডেট লাগবে।

## 🔐 Security
- `.gitignore` দিয়ে `accounts.json`, `token_cache.json`, `users.json` ইত্যাদি git-এ যাবে না
- GitHub token রেপোতে নেই — clone করতে private repo হলে নিজের token দিয়ে clone করো:
  `git clone https://<TOKEN>@github.com/memevaiya2O/zx24-guild-glorybot.git`
  clone-এর পর remote থেকে token সরাও: `git remote set-url origin https://github.com/memevaiya2O/zx24-guild-glorybot.git`
