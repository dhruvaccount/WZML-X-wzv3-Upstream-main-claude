# WZML-X wzv3 – Saare Config Variables (Easy Hinglish Guide)

Yeh guide `config.py` ke har variable ko samjhata hai. `config.py` banane ke liye `config_sample.py` ki copy karo aur sirf wahi variables badlo jo zaroori hain.

**Rules:** text values `"..."` me, numbers bina quotes ke, `True/False` bina quotes ke (capital T/F). Jo nahi samajh aaye use default par chhod do.

**Sabse zaroori:** Section 1 ke 5 variables. Baaki sab optional hain.

---

## 1. ZAROORI (Required) – inke bina bot start hi nahi hoga

Yeh 5 values pehle bhariye.

### `BOT_TOKEN`  *(default: `""`)*
Tumhare bot ka token. Telegram par @BotFather se naya bot banao, woh token dega.

Example: `BOT_TOKEN = "123456789:AAH-xxxxxxxxxxxxxxxxxxxx"`

### `OWNER_ID`  *(default: `0`)*
Tumhara apna Telegram numeric user ID (naam nahi, number). @userinfobot ya @MissRose_bot se mil jayega. Sirf yahi banda bot ka owner hoga.

Example: `OWNER_ID = 1234567890`

### `TELEGRAM_API`  *(default: `0`)*
API ID – my.telegram.org par login karke 'API development tools' me milta hai. Ek number hota hai.

Example: `TELEGRAM_API = 1234567`

### `TELEGRAM_HASH`  *(default: `""`)*
Upar wale API ID ke saath milne wala API Hash (lambi string).

Example: `TELEGRAM_HASH = "0123456789abcdef0123456789abcdef"`

### `DATABASE_URL`  *(default: `""`)*
MongoDB ka connection link. Isme bot tumhari settings, users, thumbnails sab save karta hai (restart ke baad bhi). Free me MongoDB Atlas par cluster banake 'Connect → Drivers' se link lo. Password me special character ho to URL-encode karna.

Example: `DATABASE_URL = "mongodb+srv://user:password@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority"`

## 2. Basic Bot Settings

Bot kaun use kar sakta hai, kaise dikhega, kaisa behave karega.

### `DEFAULT_LANG`  *(default: `"en"`)*
Bot ki default bhasha ka code.

Example: `DEFAULT_LANG = "en"`

### `TG_PROXY`  *(default: `None`)*
Agar tumhare server par Telegram block hai to proxy yahan do. Normally None rehne do.

Example: `TG_PROXY = {"scheme": "socks5", "hostname": "1.2.3.4", "port": 1080, "username": "user", "password": "pass"}`

### `USER_SESSION_STRING`  *(default: `""`)*
Tumhare apne Telegram account ka Pyrogram session string. Isse bot 2GB se bade (4GB tak) files upload kar sakta hai – par account Telegram Premium hona chahiye. Session string generator se banta hai. Nahi hai to khaali chhodo.

Example: `USER_SESSION_STRING = "BQA...lambi string..."`

### `CMD_SUFFIX`  *(default: `""`)*
Saare commands ke aage ek text lag jata hai. Ek hi group me do bots chalane ho to kaam aata hai (/mirror1, /leech1).

Example: `CMD_SUFFIX = "1"`

### `AUTHORIZED_CHATS`  *(default: `""`)*
Un groups/users ki ID jahan bot kaam karega (space se alag). Topic ke liye chat|topic_id. Owner ko likhne ki zarurat nahi.

Example: `AUTHORIZED_CHATS = "-1001234567890 987654321"`

### `SUDO_USERS`  *(default: `""`)*
Un logon ki user ID jinhe tum admin-jaise powers dena chahte ho (space se alag).

Example: `SUDO_USERS = "111111111 222222222"`

### `STATUS_LIMIT`  *(default: `10`)*
Status message me ek saath kitne tasks dikhaye.

Example: `STATUS_LIMIT = 10`

### `STATUS_UPDATE_INTERVAL`  *(default: `15`)*
Status message kitne second me refresh ho. Chhota rakhoge to flood-wait ka risk badhta hai.

Example: `STATUS_UPDATE_INTERVAL = 15`

### `SET_COMMANDS`  *(default: `True`)*
True = bot start par Telegram ke command menu me commands khud set kar deta hai.

Example: `SET_COMMANDS = True`

### `TIMEZONE`  *(default: `"Asia/Kolkata"`)*
Messages me time kis timezone ka dikhe.

Example: `TIMEZONE = "Asia/Kolkata"`

### `BOT_PM`  *(default: `False`)*
True = leech ki file/links tumhare bot-PM me bhi bhej deta hai (user ko pehle bot /start karna padta hai).

Example: `BOT_PM = True`

### `DELETE_LINKS`  *(default: `False`)*
True = task shuru hote hi user ka bheja hua link/message delete kar deta hai (group saaf rehta hai). Bot ke paas delete permission chahiye.

Example: `DELETE_LINKS = True`

### `INC_TASK_NOTIFY`  *(default: `False`)*
True = bot restart ke baad jo tasks adhoore reh gaye the unki notification deta hai.

Example: `INC_TASK_NOTIFY = True`

### `FORCE_SUB_IDS`  *(default: `""`)*
Channel/group ID (space se alag). User jab tak inhe join nahi karega bot use nahi kar payega. Bot ko in chats me admin banao.

Example: `FORCE_SUB_IDS = "-1001111111111 -1002222222222"`

### `MEDIA_STORE`  *(default: `True`)*
True = media ki info store karta hai taaki dobara upload jaldi ho sake.

Example: `MEDIA_STORE = True`

### `LOGIN_PASS`  *(default: `""`)*
Agar token/verify system on hai to is password se user skip kar sakta hai. Khaali = band.

Example: `LOGIN_PASS = "mypass123"`

### `VERIFY_TIMEOUT`  *(default: `0`)*
Verification ka timeout (seconds). 0 = verification band.

Example: `VERIFY_TIMEOUT = 0`

### `ENABLE_TELEMETRY`  *(default: `True`)*
True = bot crash ho to crash-report developers ke server ko jaati hai. Privacy chahiye to False kar do.

Example: `ENABLE_TELEMETRY = False`

### `WEB_ACCESS_PASSWORD`  *(default: `""`)*
Ek secret string. Isse web pages (jaise stream/selection) ke proxy passwords bante hain. Kuch bhi lamba random daal do. Khaali = khud ban jata hai.

Example: `WEB_ACCESS_PASSWORD = "my-long-secret-text-123"`

### `AUTHOR_NAME`  *(default: `"WZML-X"`)*
Telegraph pages par dikhne wala author ka naam.

Example: `AUTHOR_NAME = "MyBot"`

### `AUTHOR_URL`  *(default: `"https://t.me/WZML_X"`)*
Telegraph page par author ka link (apne channel ka link do).

Example: `AUTHOR_URL = "https://t.me/mychannel"`

### `IMDB_TEMPLATE`  *(default: `""`)*
Khaali = IMDb result naye style me dikhta hai. Purana HTML template chahiye to yahan daalo.

Example: `IMDB_TEMPLATE = ""`

## 3. Leech (Telegram par upload) Settings

File Telegram me kaise jayegi.

### `TRANSMISSION_MODE`  *(default: `"both"`)*
Upload kis se ho: bot (sirf bot, 2GB limit), user (tumhara session, 4GB premium), both (dono mix). USER_SESSION_STRING nahi hai to 'bot' rakho.

Example: `TRANSMISSION_MODE = "bot"`

### `LEECH_SPLIT_SIZE`  *(default: `0`)*
Badi file kitne bytes me todi jaye. 0 = auto (2GB, premium session ho to 4GB).

Example: `LEECH_SPLIT_SIZE = 2000000000`

### `AS_DOCUMENT`  *(default: `False`)*
True = sab kuch 'document' ki tarah bhejo (video preview nahi, quality original). False = video/photo ki tarah.

Example: `AS_DOCUMENT = False`

### `EQUAL_SPLITS`  *(default: `False`)*
True = split karte waqt saare parts barabar size ke banenge (aakhri part chhota nahi).

Example: `EQUAL_SPLITS = True`

### `MEDIA_GROUP`  *(default: `False`)*
True = split ke parts ek album (media group) me jayenge.

Example: `MEDIA_GROUP = True`

### `LEECH_PREFIX`  *(default: `""`)*
Har leech file ke naam ke aage ye text lagega.

Example: `LEECH_PREFIX = "@MyChannel - "`

### `LEECH_SUFFIX`  *(default: `""`)*
Har leech file ke naam ke peeche ye text lagega.

Example: `LEECH_SUFFIX = " [MyChannel]"`

### `LEECH_FONT`  *(default: `""`)*
Caption ka style: b (bold), i (italic), u (underline), s (strike), code, spoiler.

Example: `LEECH_FONT = "b"`

### `LEECH_CAPTION`  *(default: `""`)*
Har file ka custom caption (HTML chalta hai).

Example: `LEECH_CAPTION = "<b>Join @MyChannel</b>"`

### `THUMBNAIL_LAYOUT`  *(default: `""`)*
Thumbnail ka size WxH format me.

Example: `THUMBNAIL_LAYOUT = "1280x720"`

### `AUTO_THUMBNAIL`  *(default: `False`)*
True = thumbnail na ho to TMDb se movie poster uthake thumbnail bana deta hai.

Example: `AUTO_THUMBNAIL = True`

### `TMDB_ACCESS_TOKEN`  *(default: `""`)*
TMDb (themoviedb.org) ki API key ya token. AUTO_THUMBNAIL ke liye chahiye.

Example: `TMDB_ACCESS_TOKEN = "eyJhbGciOi..."`

### `NAME_SWAP`  *(default: `""`)*
File ke naam me words badalne ka rule. Format old:new|old2:new2.

Example: `NAME_SWAP = "720p:HD|WEB-DL:WEB"`

### `EXCLUDED_EXTENSIONS`  *(default: `""`)*
In extensions ki files upload/clone nahi hongi (space se alag).

Example: `EXCLUDED_EXTENSIONS = "txt nfo url"`

### `FFMPEG_CMDS`  *(default: `{}`)*
Pehle se bani FFmpeg commands ki list. Task me -ff naam likhne par chalti hai. Dict format.

Example: `FFMPEG_CMDS = {"subtitle": ["-i mltb.mkv -c copy -c:s srt mltb.mkv"]}`

### `SHOW_CLOUD_LINK`  *(default: `True`)*
True = leech file ke saath cloud link ka button bhi dikhata hai (jab uska link ho).

Example: `SHOW_CLOUD_LINK = True`

## 4. Log / Dump Chats (tumhare sawal wale variables)

File kahan-kahan jayegi.

### `LEECH_LOG_CHAT`  *(default: `""`)*
Leech ki file kis channel/group me jayegi. **Ab multiple chats daal sakte ho** (space se alag). Pehli ID = main upload chat, baaki sabme file ki copy jati hai. Topic ke liye chat|topic_id. Bot ko har chat me admin banao.

Example: `LEECH_LOG_CHAT = "-1001811656961 -1001933246468 -1001986631171 -1001956646438"`

### `LEECH_DUMP_CHATS`  *(default: `{}`)*
Naam wale dump chats. Task me -ud A likhoge to sirf A me file jayegi (sabme nahi). Dict format.

Example: `LEECH_DUMP_CHATS = {"A": -1001234567890, "B": -1009876543210}`

### `LEECH_DUMP_ALL`  *(default: `False`)*
True = LEECH_DUMP_CHATS ke SAARE chats me file ki copy jayegi. (Agar tum LEECH_LOG_CHAT me multiple IDs use kar rahe ho to isse False hi rehne do.)

Example: `LEECH_DUMP_ALL = False`

### `LINKS_LOG_ID`  *(default: `""`)*
Us chat ki ID jahan sab links log ho (kisne kaunsa link diya).

Example: `LINKS_LOG_ID = "-1001234567890"`

### `MIRROR_LOG_ID`  *(default: `""`)*
Mirror ke completion logs kis chat me jayen (multiple ho to space se alag).

Example: `MIRROR_LOG_ID = "-1001234567890"`

## 5. Google Drive upload

Mirror ko Google Drive par bhejne ke liye.

### `GDRIVE_ID`  *(default: `""`)*
Drive folder ya Team Drive ki ID jahan upload hoga.

Example: `GDRIVE_ID = "1AbCdEfGhIjKlMnOpQrStUvWxYz"`

### `IS_TEAM_DRIVE`  *(default: `False`)*
GDRIVE_ID Team Drive ki hai to True.

Example: `IS_TEAM_DRIVE = True`

### `INDEX_URL`  *(default: `""`)*
Tumhare Drive Index ka link, taaki direct download link bane.

Example: `INDEX_URL = "https://index.example.workers.dev/0:"`

### `USE_SERVICE_ACCOUNTS`  *(default: `False`)*
True = Service Account json files use karega (accounts/ folder me rakho). Upload limit se bachne ke liye.

Example: `USE_SERVICE_ACCOUNTS = True`

### `STOP_DUPLICATE`  *(default: `False`)*
True = Drive me pehle se wahi file/folder ho to dobara upload nahi karega.

Example: `STOP_DUPLICATE = True`

### `GD_DESP`  *(default: `"Uploaded with WZ Bot"`)*
Drive par upload hui files ka description.

Example: `GD_DESP = "Uploaded by MyBot"`

### `DEFAULT_UPLOAD`  *(default: `"rc"`)*
Mirror default me kahan jaye: gd (Google Drive) ya rc (rclone).

Example: `DEFAULT_UPLOAD = "gd"`

## 6. Rclone

Rclone se doosre cloud (OneDrive, Mega, etc.) par upload.

### `RCLONE_PATH`  *(default: `""`)*
Default rclone remote path.

Example: `RCLONE_PATH = "mydrive:/Movies"`

### `RCLONE_FLAGS`  *(default: `""`)*
Rclone ke extra flags. Format key:value|key.

Example: `RCLONE_FLAGS = "transfers:8|drive-chunk-size:128M"`

### `RCLONE_SERVE_URL`  *(default: `""`)*
Rclone serve ka public URL (rclone se direct link dene ke liye).

Example: `RCLONE_SERVE_URL = "http://1.2.3.4:8081"`

### `RCLONE_SERVE_PORT`  *(default: `0`)*
Rclone serve kis port par chale.

Example: `RCLONE_SERVE_PORT = 8081`

### `RCLONE_SERVE_USER`  *(default: `""`)*
Rclone serve ka username.

Example: `RCLONE_SERVE_USER = "admin"`

### `RCLONE_SERVE_PASS`  *(default: `""`)*
Rclone serve ka password.

Example: `RCLONE_SERVE_PASS = "strongpass"`

### `UPLOAD_PATHS`  *(default: `{}`)*
Chhote naam se upload path set karo. Task me -up naam likho. Dict format.

Example: `UPLOAD_PATHS = {"movies": "mydrive:/Movies", "tv": "1AbCdEfGhIjKlMn"}`

## 7. Premium / Extra services (zarurat ho tabhi bharo)

Nahi use karte to khaali chhodo.

### `MEGA_EMAIL`  *(default: `""`)*
Mega.nz account email (Mega download/upload ke liye).

Example: `MEGA_EMAIL = "me@mail.com"`

### `MEGA_PASSWORD`  *(default: `""`)*
Mega.nz account password.

Example: `MEGA_PASSWORD = "pass"`

### `JD_EMAIL`  *(default: `""`)*
JDownloader (my.jdownloader.org) account email.

Example: `JD_EMAIL = "me@mail.com"`

### `JD_PASS`  *(default: `""`)*
JDownloader account password.

Example: `JD_PASS = "pass"`

### `SEEDR_EMAIL`  *(default: `""`)*
Seedr.cc account email (magnet mirror ke liye).

Example: `SEEDR_EMAIL = "me@mail.com"`

### `SEEDR_PASSWORD`  *(default: `""`)*
Seedr account password.

Example: `SEEDR_PASSWORD = "pass"`

### `SEEDR_DELETE_FOLDER`  *(default: `False`)*
True = Seedr se download hone ke baad folder wahan se delete kar deta hai.

Example: `SEEDR_DELETE_FOLDER = True`

### `ALLDEBRID_API_KEY`  *(default: `""`)*
AllDebrid API key. -ad flag se premium links/magnets unlock hote hain.

Example: `ALLDEBRID_API_KEY = "xxxx"`

### `ALLDEBRID_NO_SEED_TIMEOUT`  *(default: `180`)*
-ad magnet me seeders na milein to kitne second baad cancel kare. 0 = kabhi nahi.

Example: `ALLDEBRID_NO_SEED_TIMEOUT = 180`

### `FILELION_API`  *(default: `""`)*
FileLion.cc API key.

Example: `FILELION_API = "xxxx"`

### `STREAMWISH_API`  *(default: `""`)*
StreamWish API key.

Example: `STREAMWISH_API = "xxxx"`

### `INSTADL_API`  *(default: `""`)*
Instagram downloader API key.

Example: `INSTADL_API = "xxxx"`

### `HYDRA_IP`  *(default: `""`)*
Hydra (NZB search) server ka IP/URL.

Example: `HYDRA_IP = "http://1.2.3.4:5076"`

### `HYDRA_API_KEY`  *(default: `""`)*
Hydra ki API key.

Example: `HYDRA_API_KEY = "xxxx"`

### `USENET_SERVERS`  *(default: `[{'name': 'main', 'host': '', 'port': 563,...`)*
Usenet server ki details (NZB download ke liye). Nahi use karte to jaisa hai waisa chhodo.

Example: `USENET_SERVERS = [{"name": "main", "host": "news.example.com", "port": 563, "username": "u", "password": "p", "connections": 8, "ssl": 1, ...}]`

### `YT_DLP_OPTIONS`  *(default: `""`)*
yt-dlp ke default options. Format key:value|key:value.

Example: `YT_DLP_OPTIONS = "format:bestvideo+bestaudio|writethumbnail:True"`

## 8. Torrent / Web selection

### `BASE_URL`  *(default: `""`)*
Bot ka public web link (torrent me file select karne wale page ke liye). **Docker compose ke tunnel ke saath yeh khud set ho jata hai**, to khaali chhod sakte ho. Tunnel hata kar port khologe to http://IP:8080 likho.

Example: `BASE_URL = "http://1.2.3.4:8080"`

### `WEB_PINCODE`  *(default: `True`)*
True = web file-selection page par pincode maangta hai (security).

Example: `WEB_PINCODE = True`

### `TORRENT_TIMEOUT`  *(default: `0`)*
Dead torrent kitne second baad cancel ho. 0 = band.

Example: `TORRENT_TIMEOUT = 3600`

## 9. Task Limits (size/count ki limit)

Sab size limits GB me hain. 0 = unlimited.

### `DIRECT_LIMIT`  *(default: `0`)*
Direct link download ki max size.

Example: `DIRECT_LIMIT = 50`

### `MEGA_LIMIT`  *(default: `0`)*
Mega download ki max size.

Example: `MEGA_LIMIT = 50`

### `TORRENT_LIMIT`  *(default: `0`)*
Torrent download ki max size.

Example: `TORRENT_LIMIT = 100`

### `GD_DL_LIMIT`  *(default: `0`)*
Google Drive se download ki max size.

Example: `GD_DL_LIMIT = 100`

### `RC_DL_LIMIT`  *(default: `0`)*
Rclone se download ki max size.

Example: `RC_DL_LIMIT = 100`

### `CLONE_LIMIT`  *(default: `0`)*
Drive clone ki max size.

Example: `CLONE_LIMIT = 100`

### `JD_LIMIT`  *(default: `0`)*
JDownloader download ki max size.

Example: `JD_LIMIT = 50`

### `NZB_LIMIT`  *(default: `0`)*
Usenet (NZB) download ki max size.

Example: `NZB_LIMIT = 50`

### `SEEDR_LIMIT`  *(default: `0`)*
Seedr download ki max size.

Example: `SEEDR_LIMIT = 50`

### `YTDLP_LIMIT`  *(default: `0`)*
yt-dlp download ki max size.

Example: `YTDLP_LIMIT = 20`

### `PLAYLIST_LIMIT`  *(default: `0`)*
Playlist me se max kitne videos.

Example: `PLAYLIST_LIMIT = 20`

### `LEECH_LIMIT`  *(default: `0`)*
Leech (Telegram upload) ki max size.

Example: `LEECH_LIMIT = 20`

### `EXTRACT_LIMIT`  *(default: `0`)*
Extract hone wali file ki max size.

Example: `EXTRACT_LIMIT = 20`

### `ARCHIVE_LIMIT`  *(default: `0`)*
Zip banne wale archive ki max size.

Example: `ARCHIVE_LIMIT = 20`

### `STORAGE_LIMIT`  *(default: `0`)*
Server par itni GB jagah bachni chahiye. Kam bachi to naye downloads cancel.

Example: `STORAGE_LIMIT = 10`

### `BOT_MAX_TASKS`  *(default: `0`)*
Bot ek saath kitne tasks (queued bhi gine jayenge) chalaye. 0 = unlimited.

Example: `BOT_MAX_TASKS = 10`

### `USER_MAX_TASKS`  *(default: `0`)*
Ek user ke max concurrent tasks.

Example: `USER_MAX_TASKS = 3`

### `USER_TIME_INTERVAL`  *(default: `0`)*
Ek user ke do tasks ke beech cooldown (second).

Example: `USER_TIME_INTERVAL = 60`

### `QUEUE_ALL`  *(default: `0`)*
Download+upload milakar max parallel tasks.

Example: `QUEUE_ALL = 5`

### `QUEUE_DOWNLOAD`  *(default: `0`)*
Max parallel downloads.

Example: `QUEUE_DOWNLOAD = 3`

### `QUEUE_UPLOAD`  *(default: `0`)*
Max parallel uploads.

Example: `QUEUE_UPLOAD = 3`

## 10. Disable switches (feature band karo, RAM bachao)

True karoge to wo feature band. VPS chhota hai to JD/NZB/RSS band karna accha rehta hai.

### `DISABLE_TORRENTS`  *(default: `False`)*
Saare torrent downloads band.

Example: `DISABLE_TORRENTS = False`

### `DISABLE_LEECH`  *(default: `False`)*
Leech band.

Example: `DISABLE_LEECH = False`

### `DISABLE_MIRROR`  *(default: `False`)*
Mirror band.

Example: `DISABLE_MIRROR = False`

### `DISABLE_BULK`  *(default: `False`)*
Bulk tasks (-b, ek saath bahut saare links) band.

Example: `DISABLE_BULK = False`

### `DISABLE_MULTI`  *(default: `False`)*
Multi (ek command se kai tasks) band.

Example: `DISABLE_MULTI = False`

### `DISABLE_SEED`  *(default: `False`)*
Torrent ke baad seeding band.

Example: `DISABLE_SEED = True`

### `DISABLE_FF_MODE`  *(default: `False`)*
FFmpeg processing mode band.

Example: `DISABLE_FF_MODE = False`

### `DISABLE_MEGA`  *(default: `False`)*
Mega processor band.

Example: `DISABLE_MEGA = True`

### `DISABLE_JD`  *(default: `False`)*
JDownloader band (≈256–500MB RAM bachti hai).

Example: `DISABLE_JD = True`

### `DISABLE_NZB`  *(default: `False`)*
Usenet/SABnzbd band (≈100–200MB RAM bachti hai).

Example: `DISABLE_NZB = True`

### `DISABLE_SEEDR`  *(default: `False`)*
Seedr band.

Example: `DISABLE_SEEDR = True`

### `DISABLE_RSS`  *(default: `False`)*
RSS monitoring band (CPU bachta hai).

Example: `DISABLE_RSS = True`

### `DISABLE_SEARCH`  *(default: `False`)*
Torrent search band.

Example: `DISABLE_SEARCH = True`

### `DISABLE_STREAM`  *(default: `False`)*
/stream aur stream server band.

Example: `DISABLE_STREAM = False`

### `DISABLE_YTDLP`  *(default: `False`)*
YouTube/yt-dlp downloads band.

Example: `DISABLE_YTDLP = False`

### `DISABLE_PLUGINS`  *(default: `False`)*
Plugin system poora band.

Example: `DISABLE_PLUGINS = False`

## 11. Speed / Hyper download (Telegram transfers tez karne ke liye)

### `USE_HYPER`  *(default: `True`)*
True = Telegram upload/download tez karne wala HyperDL/HyperUP on.

Example: `USE_HYPER = True`

### `HELPER_TOKENS`  *(default: `""`)*
Extra bot tokens (space se alag). Zyada bots = parallel me zyada tez transfer. Khaali chhod sakte ho.

Example: `HELPER_TOKENS = "111:AAA 222:BBB"`

### `STREAM_TOKENS`  *(default: `""`)*
Sirf /stream aur /dl ke liye alag bot tokens, taaki mirror/leech slow na ho.

Example: `STREAM_TOKENS = "333:CCC"`

## 12. Performance / Resources

Default theek hain, sirf chhote VPS par tune karo.

### `MEM_BUDGET`  *(default: `0`)*
Transfer buffers ke liye max RAM (MB). 0 = auto.

Example: `MEM_BUDGET = 512`

### `MEM_DEEP_STATS`  *(default: `False`)*
True = /memory me zyada detail (par har baar thoda CPU lagta hai).

Example: `MEM_DEEP_STATS = False`

### `CPU_LIMIT`  *(default: `20`)*
Background services (JD, SABnzbd) ko max kitna % CPU.

Example: `CPU_LIMIT = 20`

### `FFMPEG_CORES`  *(default: `"auto"`)*
FFmpeg ko kitne CPU cores: auto (60%), all, ek number (5), ya percent (75%).

Example: `FFMPEG_CORES = "auto"`

### `THROTTLE_SERVICES`  *(default: `"auto"`)*
FFmpeg ke time background services ko slow kare? auto / always / never.

Example: `THROTTLE_SERVICES = "auto"`

## 13. Images (bot ke messages me photo)

### `USE_IMAGES`  *(default: `False`)*
True = bot ke messages par random photo lagti hai.

Example: `USE_IMAGES = True`

### `IMG_SEARCH`  *(default: `""`)*
Start par in keywords se wallpapers auto-fetch hote hain (comma se alag).

Example: `IMG_SEARCH = "anime, nature, space"`

### `IMG_PAGE`  *(default: `1`)*
Har keyword ke kitne pages (~70 images/page) uthaye.

Example: `IMG_PAGE = 1`

### `IMG_SOURCES`  *(default: `['wallpaperflare']`)*
Images kahan se aayein: wallpaperflare, peapix, wallhaven.

Example: `IMG_SOURCES = ["wallpaperflare"]`

## 14. RSS, Search, Plugins

### `RSS_DELAY`  *(default: `600`)*
RSS feeds kitne second baad check ho.

Example: `RSS_DELAY = 600`

### `RSS_CHAT`  *(default: `""`)*
RSS ke notifications kis chat me jayen.

Example: `RSS_CHAT = "-1001234567890"`

### `RSS_SIZE_LIMIT`  *(default: `0`)*
RSS se auto download ki max size (GB). 0 = unlimited.

Example: `RSS_SIZE_LIMIT = 0`

### `SEARCH_API_LINK`  *(default: `""`)*
Torrent search API app ka URL.

Example: `SEARCH_API_LINK = "https://my-search-api.example.com"`

### `SEARCH_LIMIT`  *(default: `0`)*
Har site se max kitne search results. 0 = API ka default.

Example: `SEARCH_LIMIT = 20`

### `SEARCH_PLUGINS`  *(default: `['https://raw.githubusercontent.com/qbitto...`)*
qBittorrent search plugin URLs ki list. Jaisa hai waisa chhod sakte ho.

Example: `SEARCH_PLUGINS = ["https://raw.githubusercontent.com/.../piratebay.py"]`

### `PLUGIN_INDEXES`  *(default: `[]`)*
Official plugin index ke upar extra plugin index URLs.

Example: `PLUGIN_INDEXES = ["https://example.com/plugins.json"]`

## 15. YouTube upload

### `YT_DESP`  *(default: `"Uploaded to YouTube by WZML-X bot"`)*
YouTube par upload hue video ka description.

Example: `YT_DESP = "Uploaded by MyBot"`

### `YT_TAGS`  *(default: `['telegram', 'bot', 'youtube']`)*
YouTube video ke tags (list).

Example: `YT_TAGS = ["telegram", "bot"]`

### `YT_CATEGORY_ID`  *(default: `22`)*
YouTube category number (22 = People & Blogs).

Example: `YT_CATEGORY_ID = 22`

### `YT_PRIVACY_STATUS`  *(default: `"unlisted"`)*
public / unlisted / private.

Example: `YT_PRIVACY_STATUS = "unlisted"`

## 16. Update

### `UPSTREAM_REPO`  *(default: `""`)*
GitHub repo ka link jisse bot start par code update le. **Khaali chhodo** – nahi to tumhare patched files upstream se overwrite ho sakte hain. Apna fork ho to uska link do.

Example: `UPSTREAM_REPO = "https://github.com/yourname/your-fork"`

### `UPSTREAM_BRANCH`  *(default: `"wzv3"`)*
Update ke liye branch.

Example: `UPSTREAM_BRANCH = "wzv3"`

## 17. Big Task Rule (added by the patch)

Limits how many heavy tasks one user can run at the same time **in one bot**. Owner and sudo users are exempt. The check runs once the task's size is known.

### `BIG_TASK_SIZE`  *(default: `0` = off)*
Size in GB. Any task this big or bigger counts as a "big task".

Example: `BIG_TASK_SIZE = 40`  (a 40 GB or larger task is big)

### `HEAVY_TASK_SIZE`  *(default: `0` = off)*
Size in GB. A "heavy" task (torrent, extract, archive/zip, or a leech that needs splitting) this big or bigger counts as big, even if it is below `BIG_TASK_SIZE`. Leech splitting is detected by the total size being above the split size, so it is approximate.

Example: `HEAVY_TASK_SIZE = 30`  (a 30 GB torrent or extraction is big)

### `BIG_TASK_LIMIT`  *(default: `1`)*
How many big tasks one user can run at once in this bot.

Example: `BIG_TASK_LIMIT = 1`

With the three examples above, a user can run one big task at a time in each bot. The second one is rejected with a "Big Task Limit" message until the first finishes or is cancelled.

### `BIG_TASK_BOT_LIMIT`  *(default: `0` = off)*
How many big tasks the **whole bot** (all users together) can run at once. When it is full, a new big task is rejected with a "Bot Busy – try another bot or wait" message. Owner and sudo tasks are not counted.

Example: `BIG_TASK_BOT_LIMIT = 2`


## 18. Usage tracking (/usage)

The bot records, per user and per day, how many tasks were added and how many GB were downloaded and uploaded. Only the owner and sudo users can read it. The data goes into its own database collections (`usage_daily`, `usage_total`) and never touches your existing data. It needs `DATABASE_URL`. Each bot has its own database, so each bot keeps its own numbers.

### `DISABLE_USAGE_TRACKING`  *(default: `False`)*
Set `True` to stop recording. It is also in `/bsetting` → Module Settings → On/Off Settings.

Example: `DISABLE_USAGE_TRACKING = True`

**Commands (owner/sudo only)**
- `/usage` : today's top users and all-time top users, with totals.
- `/usage 123456789` : one user, last 7 days plus the overall total. Add a number for more days: `/usage 123456789 14` (max 31).
- `/usage @username`, or reply to a user's message with `/usage`.
- `/usage today`, `/usage yesterday`, `/usage 2026-12-01` : every user on that day.
- `/usage help` : short help.

**Starting a new cycle (clear the numbers)**
- `/clearusage` : shows what would be archived and asks you to confirm. Nothing changes yet.
- `/clearusage confirm` (or `/clearusage confirm December cycle` to name it) : archives the current numbers as the next cycle and starts again from 0. You have 2 minutes to confirm, and only the person who asked can confirm.
- `/previousstats` : list of archived cycles (number, dates, users, tasks, GB).
- `/previousstats 2` : top users of cycle 2. `/previousstats 2 123456789` or `@user`, or reply to a user's message : one user's day-by-day numbers in that cycle.
- Nothing is deleted when you clear: the old numbers move to the archive. If the archive cannot be written, the live numbers are put back unchanged.

**What is counted**
- **Tasks:** when a task is added and starts.
- **Down:** size of the download when it finishes.
- **Up:** size uploaded when the upload finishes.
- **Cloned:** Drive/Telegram clones are server-side copies, so they are counted separately and do not add to Down or Up.
- Days follow the bot's `TIMEZONE`. Cancelled or failed uploads are not counted as uploaded.
