#!/bin/bash
# ZX24 BR Rank Glory - ready to run with Guild 3107862595, BD, 4 accounts
# WARNING: This creates real Free Fire guest accounts on Garena servers
# and auto-plays BR matches to farm Glory. Use at your own risk (ToS / ban risk).
cd "$(dirname "$0")"
pip install -q aiohttp requests pycryptodome google-play-scraper httpx protobuf-decoder protobuf urllib3
printf "1\n1\n3107862595\n" | python3 main.py
