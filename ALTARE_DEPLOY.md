# Altare Deploy Fix - guild-glorybot.go.altare.global 502

## সমস্যা (Problem)
`https://guild-glorybot.go.altare.global` -> Cloudflare 502 "This app isn't responding"
কারণ:
1. App `main.py` চালালে web server শুরু হয় না, wizard-এ আটকে থাকে
2. App 20000 পোর্টে শোনে, Altare `$PORT` আশা করে
3. Altare console-এ app stopped

## ফিক্স (Fixed in this repo)
- `main.py`: `WEB_PORT = int(os.environ.get("PORT", "20000"))`
- `run_all.py`: web dashboard চালায়, `$PORT`-এ লিসেন করে (Altare compatible)
- `Dockerfile`, `Procfile`, `start.sh` যোগ করা হয়েছে

## Altare Console-এ যা করবে
1. Altare console খোলো -> তোমার app `guild-glorybot` সিলেক্ট করো
2. **Start** বাটনে ক্লিক করো (app stopped আছে)
3. Start Command / Build settings:
   - Build: `pip install -r requirements.txt`
   - Start: `python3 run_all.py`  অথবা  `bash start.sh`
   - Port: Altare যেটা দেয় সেটাই (`$PORT`) - কোড অটো নেবে, হাতে 20000 দিও না
4. Environment: `PORT` হাতে সেট করো না, Altare অটো দেয়। `ADMIN_PASSWORD` চাইলে সেট করো।
5. Deploy / Restart করো, logs দেখো: `Web dashboard: http://0.0.0.0:<PORT>` আসতে হবে
6. তারপর https://guild-glorybot.go.altare.global/login খুলবে

## VPS / Linux-এও একই
```bash
git clone https://github.com/memevaiya2O/zx24-guild-glorybot.git
cd zx24-guild-glorybot
pip install -r requirements.txt
PORT=20000 python3 run_all.py
```

## ⚠️
- `python3 main.py` একা চালালে web আসবে না (wizard mode) - Altare-এ সবসময় `run_all.py` চালাও
- Real guild bot (আসল অ্যাকাউন্ট) Altare-এ চলবে না - সেটা VPS wizard mode-এ লাগবে (`run_guild_3107862595.sh`)
