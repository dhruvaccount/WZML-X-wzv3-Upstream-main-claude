from asyncio import gather
from html import escape

from ..core.tg_client import TgClient
from ..helper.ext_utils.bot_utils import new_task
from ..helper.ext_utils.status_utils import get_readable_file_size as _size
from ..helper.ext_utils.usage_tracker import (
    days_ago,
    get_names,
    leaderboard,
    today,
    user_rows,
)
from ..helper.telegram_helper.message_utils import send_message

DEFAULT_DAYS = 7
MAX_DAYS = 60

HELP = (
    "<b>Usage stats</b> (Owner &amp; Sudo)\n\n"
    "<code>/{c}</code> : top users + bot-wide totals\n"
    "<code>/{c} user_id [days]</code> : one user, per day + overall\n"
    "<code>/{c} [days]</code> as a reply to a user's message\n"
    f"<code>days</code> defaults to {DEFAULT_DAYS}, max {MAX_DAYS}."
)


def _cmd(message):
    return message.text.split(maxsplit=1)[0].lstrip("/").split("@")[0]


async def _name(uid, names=None):
    """Stored name first (saved when the user starts a task), then Telegram, then the id."""
    if names is None:
        names = await get_names([uid])
    if stored := names.get(uid):
        return escape(stored)
    try:
        user = await TgClient.bot.get_users(uid)
        return escape(user.first_name or str(uid))
    except Exception:
        return str(uid)


async def _mention(uid, names=None):
    return f"<a href='tg://user?id={uid}'>{await _name(uid, names)}</a>"


def _line(tasks, dl, ul):
    return f"{tasks} tasks | ↓ {_size(dl)} | ↑ {_size(ul)}"


async def _target(message, args):
    """-> (user_id | None, days, error)"""
    days = DEFAULT_DAYS
    uid = None
    rest = []
    for arg in args:
        if uid is None and arg.lstrip("-").isdigit() and len(arg) > 5:
            uid = int(arg)
        elif uid is None and arg.startswith("@"):
            try:
                uid = (await TgClient.bot.get_users(arg)).id
            except Exception:
                return None, days, f"Can't find user {escape(arg)}."
        else:
            rest.append(arg)
    for arg in rest:
        if arg.isdigit():
            days = min(max(int(arg), 1), MAX_DAYS)
    if uid is None and (reply := message.reply_to_message) and reply.from_user:
        uid = reply.from_user.id
    return uid, days, ""


async def _user_report(uid, days):
    rows, persistent = await user_rows(uid)
    mention = await _mention(uid)
    if not rows:
        return f"No usage recorded yet for {mention} (<code>{uid}</code>)."
    by_day = {r["day"]: r for r in rows}
    total_tasks = sum(r["tasks"] for r in rows)
    total_dl = sum(r["dl"] for r in rows)
    total_ul = sum(r["ul"] for r in rows)
    first = rows[-1]["day"]
    now = by_day.get(today(), {"tasks": 0, "dl": 0, "ul": 0})

    out = [
        f"⌬ <b><u>Usage</u></b> — {mention} (<code>{uid}</code>)",
        "│",
        f"┟ <b>Today</b> ({today()}) → {_line(now['tasks'], now['dl'], now['ul'])}",
        f"┠ <b>Overall</b> → {_line(total_tasks, total_dl, total_ul)}",
        f"┠ <b>Total Bandwidth</b> → {_size(total_dl + total_ul)}",
        f"┠ <b>Active Days</b> → {len(rows)}",
        f"┖ <b>Tracking Since</b> → {first}",
        "",
        f"<b>Last {days} days</b>",
    ]
    table = [f"{'Date':<10}  {'Tasks':>5}  {'Down':>9}  {'Up':>9}"]
    w_tasks = w_dl = w_ul = 0
    for n in range(days):
        day = days_ago(n)
        row = by_day.get(day)
        if not row:
            continue
        w_tasks += row["tasks"]
        w_dl += row["dl"]
        w_ul += row["ul"]
        table.append(
            f"{day:<10}  {row['tasks']:>5}  {_size(row['dl']):>9}  {_size(row['ul']):>9}"
        )
    if len(table) == 1:
        out.append("<i>No activity in this period.</i>")
    else:
        table.append("-" * len(table[0]))
        table.append(f"{'Sum':<10}  {w_tasks:>5}  {_size(w_dl):>9}  {_size(w_ul):>9}")
        out.append("<pre>" + "\n".join(table) + "</pre>")
    if not persistent:
        out.append(
            "\n<i>⚠ No DATABASE_URL: stats are kept in memory and reset on restart.</i>"
        )
    return "\n".join(out)


async def _top_block(title, users, total):
    if not users:
        return [f"<b>{title}</b>", "<i>No data.</i>"]
    known = await get_names([u["uid"] for u in users])
    names = await gather(*[_mention(u["uid"], known) for u in users])
    out = [
        f"<b>{title}</b>",
        f"{total['users']} users | {_line(total['tasks'], total['dl'], total['ul'])}",
    ]
    for i, (u, name) in enumerate(zip(users, names), 1):
        out.append(
            f"{i}. {name} (<code>{u['uid']}</code>) → "
            f"{_line(u['tasks'], u['dl'], u['ul'])}"
        )
    return out


async def _overview():
    t_users, t_total, persistent = await leaderboard(today())
    a_users, a_total, _ = await leaderboard(None)
    out = ["⌬ <b><u>Usage Overview</u></b>", ""]
    out += await _top_block(f"Today ({today()})", t_users, t_total)
    out.append("")
    out += await _top_block("Overall", a_users, a_total)
    out.append("")
    out.append(
        "<i>Use /{c} user_id to see one user's daily breakdown.</i>"
    )
    if not persistent:
        out.append(
            "\n<i>⚠ No DATABASE_URL: stats are kept in memory and reset on restart.</i>"
        )
    return "\n".join(out)


@new_task
async def usage_stats(_, message):
    cmd = _cmd(message)
    args = message.text.split()[1:]
    if args and args[0].lower() in ("help", "-h"):
        return await send_message(message, HELP.format(c=cmd))
    uid, days, error = await _target(message, args)
    if error:
        return await send_message(message, error)
    if uid is None and args and not any(a.isdigit() for a in args):
        return await send_message(message, HELP.format(c=cmd))
    if uid is None:
        text = (await _overview()).replace("{c}", cmd)
    else:
        text = await _user_report(uid, days)
    await send_message(message, text)
