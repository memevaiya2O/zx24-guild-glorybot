# ZX24 VPS Deploy - Guild 3107862595 (BD)

## তুমি VPS-এ যা করবে (আসল অ্যাকাউন্ট সেখানে তৈরি হবে)
আমি এখান থেকে আসল Free Fire অ্যাকাউন্ট বানাতে পারবো না, কিন্তু এই প্যাকেজ VPS-এ গিয়ে চালালেই
wizard তোমার জন্য 4টা অ্যাকাউন্ট বানিয়ে গিল্ড 3107862595-এ জয়েন করাবে।

## 1. ফাইল আপলোড
এই zip টা VPS-এ আপলোড করে:
```bash
unzip zx_guild-glorybot_FIXED_VPS.zip
cd zx_guild-glorybot
```

## 2. ডিপেন্ডেন্সি ইনস্টল
```bash
pip install aiohttp requests pycryptodome google-play-scraper httpx protobuf-decoder protobuf urllib3
# অথবা
pip3 install -r requirements.txt
```

## 3. চালাও (Guild 3107862595 সহ)
```bash
chmod +x run_guild_3107862595.sh
./run_guild_3107862595.sh
```
এটা wizard-এ অটো ইনপুট দেবে: `1 (4 accounts) -> 1 (BD) -> 3107862595`
তারপর:
- Garena API দিয়ে 4টা Guest Account তৈরি হবে
- Auto Bio / Banner / Homer সেট হবে
- প্রতিটা অ্যাকাউন্ট গিল্ড 3107862595-এ জয়েন করবে (external join API দিয়ে)
- accounts.json-এ সেভ হবে
- BR Bot লঞ্চ হবে

## 4. ওয়েব ড্যাশবোর্ড (ঐচ্ছিক)
```bash
python3 run_all.py
# http://<VPS-IP>:20000/login
# admin password default: ZX24 (env ADMIN_PASSWORD দিয়ে বদলাও)
```

## 5. মনিটর
```bash
python3 monitor.py 5 60
# প্রতি 60 সেকেন্ডে 5 বার গিল্ড/স্ট্যাটস চেক করবে
```

## সতর্কতা
- Garena ToS অনুযায়ী এটা বট/অটোমেশন - অ্যাকাউন্ট/IP ব্যান হতে পারে, নিজ দায়িত্বে চালাও
- OB55 ভার্সন + DataDome cookie পুরনো হতে পারে, কাজ না করলে কোড আপডেট লাগবে
- VPS IP BD হলে ভালো, না হলে BD রেজিস্ট্রেশনে রেট-লিমিট আসতে পারে

## ফাইল লিস্ট
- main.py (patched), br_engine.py, guest_generator.py, *_pb2.py, homor_rudp.py, message_ids.py
- templates/*.html (fixed web UI)
- run_all.py, monitor.py, web_runner.py
- guild_config.json (3107862595, BD, 4)
- run_guild_3107862595.sh
- accounts.json.example (ফরম্যাট উদাহরণ, আসল অ্যাকাউন্ট না)
- FIXED.md, RUN_LOG.txt
