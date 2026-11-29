# WZML-X wzv3 (multi-log patched) – VPS par Deploy kaise kare

Yeh guide Ubuntu VPS + Docker Compose ke liye hai. Har step copy-paste karke chalao.

> **Ubuntu 18.04 ka note:** 18.04 ab end-of-life hai. Naya Docker/Compose us par install na ho to VPS ko **Ubuntu 20.04 ya 22.04** me upgrade/reinstall karna sabse safe rasta hai. Neeche Step 1 me pehle try karo, fail ho to upgrade karo.

---

## Step 0 – Pehle yeh cheezein ready rakho
1. **Bot token** – Telegram par @BotFather se bot banao.
2. **TELEGRAM_API aur TELEGRAM_HASH** – my.telegram.org → API development tools.
3. **OWNER_ID** – apna numeric Telegram ID (@userinfobot se).
4. **MongoDB link (DATABASE_URL)** – MongoDB Atlas par free cluster banao, Connect → Drivers se link lo. Network Access me `0.0.0.0/0` allow karo (ya VPS ka IP).
5. **Dump channels ki IDs** – jahan leech ki file jayegi (`-100...`). **Bot ko un sab channels me admin banao.**

## Step 1 – Docker aur Compose install
```bash
sudo apt update && sudo apt install -y curl unzip nano
curl -fsSL https://get.docker.com | sudo sh
sudo systemctl enable --now docker
docker --version
docker compose version
```
- `docker compose version` chal gaya to aage badho.
- Agar `docker compose` nahi mila, standalone compose lo:
```bash
sudo curl -L "https://github.com/docker/compose/releases/download/v2.29.7/docker-compose-linux-x86_64" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
docker-compose version
```
Phir neeche har jagah `docker compose` ki jagah `docker-compose` likho.

## Step 2 – Zip upload aur unzip
Zip ko VPS par bhejo (WinSCP / `scp`), phir:
```bash
unzip WZML-X-wzv3-multilog.zip
cd WZML-X-wzv3
```

## Step 3 – Purana bot band karo (agar same BOT_TOKEN use kar rahe ho)
Ek hi token par do bot ek saath chalenge to conflict hoga. Purane folder me jaake:
```bash
cd ~/purana-bot-folder
docker compose down
cd ~/WZML-X-wzv3
```

## Step 4 – config.py banao
```bash
cp config_sample.py config.py
nano config.py
```
**Pehle `config.py` banao, tabhi `docker compose up` chalao.** Warna Docker `config.py` ko folder bana deta hai aur bot start nahi hoga.

Kam se kam yeh bharo:
```python
BOT_TOKEN = "123456:AAxxxx"
OWNER_ID = 1234567890
TELEGRAM_API = 1234567
TELEGRAM_HASH = "abcdef..."
DATABASE_URL = "mongodb+srv://user:pass@cluster0.xxxx.mongodb.net/?retryWrites=true&w=majority"

AUTHORIZED_CHATS = "-1001234567890"          # jis group me bot use hoga
TRANSMISSION_MODE = "bot"                    # USER_SESSION_STRING nahi hai to "bot"
LEECH_LOG_CHAT = "-1001811656961 -1001933246468 -1001986631171 -1001956646438"
WEB_ACCESS_PASSWORD = "koi-lamba-random-secret"
UPSTREAM_REPO = ""                           # khaali rakho
```
Save: `Ctrl+O`, Enter, `Ctrl+X`. Baaki variables ke matlab `VARIABLES_GUIDE.md` me hain.

## Step 5 – Folders banao
```bash
mkdir -p accounts downloads
```

## Step 6 – Build aur start
```bash
docker compose up -d --build
```
Pehli baar 5–15 minute lag sakte hain (image download hoti hai).

## Step 7 – Check karo bot chal raha hai
```bash
docker compose ps
docker compose logs -f app
```
Logs me error na ho to Telegram par bot ko `/start` bhejo. Log dekhna band karne ke liye `Ctrl+C` (bot chalta rahega).

Web link (torrent file select wagairah) dekhna ho:
```bash
docker compose logs tunnel | grep trycloudflare
```
Yeh link bot khud `BASE_URL` me laga leta hai. **Dhyan:** tunnel chalte waqt tumhara khud ka `BASE_URL` overwrite ho jata hai. Apna IP/port use karna ho to `docker-compose.yml` me `tunnel` service hata do, `app` me ye add karo, phir `BASE_URL = "http://VPS-IP:8080"` likho:
```yaml
    ports:
      - "8080:8080"
```

## Step 8 – Multi-dump test
1. Group me chhota file `/leech <link>` se bhejo.
2. File `LEECH_LOG_CHAT` ki **pehli** chat me aayegi aur baaki teeno chats me uski copy aayegi.
3. Na aaye to `docker compose logs app | grep -i "forward"` dekho.

## Config badalna ho to
```bash
nano config.py
docker compose restart app
```
(Agar kisi value ko bot ke `/bsetting` se badla hai, wo database me save hoti hai – wahan se bhi check kar lo.)

## Update / band / hatana
```bash
docker compose down                 # band
docker compose up -d --build        # dobara build + start
docker compose logs --tail 100 app  # last logs
```

## Aam problems
| Problem | Kya karo |
|---|---|
| `config.py` folder ban gaya | `docker compose down; rm -rf config.py; cp config_sample.py config.py`, edit, phir `up -d --build` |
| `variable is missing` error | BOT_TOKEN / OWNER_ID / TELEGRAM_API / TELEGRAM_HASH bharo |
| MongoDB connect nahi ho raha | Atlas Network Access me IP allow karo, password me special character ho to URL-encode karo |
| `Chat not found` | Bot us channel me admin hai? ID `-100` se shuru hai? |
| Kisi ek dump chat me copy nahi aayi | Bot us chat me admin banao, ID sahi check karo (logs me `Failed to forward to ...` dikhega) |
| 2GB se badi file fail | `USER_SESSION_STRING` (Premium account) daalo aur `TRANSMISSION_MODE = "both"` karo |
| Bot restart ke baad settings gayab | `DATABASE_URL` sahi hai? Mongo connected hai? |
| `docker compose` command nahi mila | Step 1 ka standalone `docker-compose` wala tareeka |
| Disk full | `docker image prune -a` (purani images hatata hai) |
