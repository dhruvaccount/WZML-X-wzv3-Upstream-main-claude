"""Per-user daily usage: tasks added, bytes downloaded, bytes uploaded.

Stored in MongoDB (collection `usage`, one doc per user per day) so it survives
restarts. Without DATABASE_URL it falls back to memory (lost on restart).
Days are cut at midnight in Config.TIMEZONE.
"""

from datetime import datetime, timedelta

from pytz import timezone

from ... import LOGGER
from ...core.config_manager import Config
from .db_handler import database

# (uid, day) -> [tasks, dl, ul]; only used when there is no database
_mem = {}


def _tz():
    try:
        return timezone(Config.TIMEZONE)
    except Exception:
        return timezone("UTC")


def today():
    return datetime.now(_tz()).strftime("%Y-%m-%d")


def days_ago(n):
    """Day string n days before today (n=0 -> today)."""
    return (datetime.now(_tz()) - timedelta(days=n)).strftime("%Y-%m-%d")


async def _add(user_id, tasks=0, dl=0, ul=0):
    if not user_id:
        return
    day = today()
    try:
        if await database.add_usage(user_id, day, tasks, dl, ul):
            return
    except Exception as e:
        LOGGER.warning(f"Usage tracking (db) failed for {user_id}: {e}")
        return
    row = _mem.setdefault((user_id, day), [0, 0, 0])
    row[0] += tasks
    row[1] += dl
    row[2] += ul


# uid -> display name (cache, and the store when there is no database)
_names = {}


async def remember_user(user_id, name):
    """Save the user's name; hits the DB only when it is new or changed."""
    name = (name or "").strip()
    if not user_id or not name or _names.get(user_id) == name:
        return
    try:
        await database.set_usage_name(user_id, name)
    except Exception as e:
        LOGGER.warning(f"Usage name save failed for {user_id}: {e}")
        return
    _names[user_id] = name


async def get_names(user_ids):
    """{uid: name} for the ids we know a name for."""
    user_ids = list(user_ids)
    names = {u: _names[u] for u in user_ids if u in _names}
    missing = [u for u in user_ids if u not in names]
    if missing:
        try:
            found = await database.get_usage_names(missing)
        except Exception as e:
            LOGGER.warning(f"Usage names read failed: {e}")
            found = None
        for uid, name in (found or {}).items():
            if name:
                names[uid] = name
                _names[uid] = name
    return names


async def record_task(user_id):
    await _add(user_id, tasks=1)


async def record_download(user_id, size):
    if size and size > 0:
        await _add(user_id, dl=int(size))


async def record_upload(user_id, size):
    if size and size > 0:
        await _add(user_id, ul=int(size))


async def user_rows(user_id):
    """All daily rows of a user, newest first. Also returns whether it is persistent."""
    try:
        rows = await database.get_user_usage(user_id)
    except Exception as e:
        LOGGER.warning(f"Usage read failed for {user_id}: {e}")
        rows = None
    if rows is not None:
        return rows, True
    rows = [
        {"day": day, "tasks": v[0], "dl": v[1], "ul": v[2]}
        for (uid, day), v in _mem.items()
        if uid == user_id
    ]
    rows.sort(key=lambda r: r["day"], reverse=True)
    return rows, False


async def leaderboard(since_day=None, limit=10):
    """(top users, bot-wide totals, persistent?)"""
    try:
        res = await database.get_usage_leaderboard(since_day, limit)
    except Exception as e:
        LOGGER.warning(f"Usage leaderboard failed: {e}")
        res = None
    if res is not None:
        return res[0], res[1], True
    per_user = {}
    for (uid, day), v in _mem.items():
        if since_day and day < since_day:
            continue
        agg = per_user.setdefault(uid, {"uid": uid, "tasks": 0, "dl": 0, "ul": 0})
        agg["tasks"] += v[0]
        agg["dl"] += v[1]
        agg["ul"] += v[2]
    users = sorted(per_user.values(), key=lambda u: u["dl"] + u["ul"], reverse=True)
    total = {
        "users": len(users),
        "tasks": sum(u["tasks"] for u in users),
        "dl": sum(u["dl"] for u in users),
        "ul": sum(u["ul"] for u in users),
    }
    return users[:limit], total, False
