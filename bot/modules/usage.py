from re import fullmatch

from .. import LOGGER
from ..core.config_manager import Config
from ..helper.ext_utils import usage_tracker as ut
from ..helper.ext_utils.bot_utils import new_task
from ..helper.ext_utils.db_handler import database
from ..helper.telegram_helper.message_utils import send_message

HELP = (
    "<b>Usage tracking</b> (owner/sudo)\n"
    "<code>/usage</code> - today and all-time top users\n"
    "<code>/usage 123456789 [days]</code> - one user, last N days (default 7)\n"
    "<code>/usage @username</code> or reply to a user's message\n"
    "<code>/usage today</code>, <code>yesterday</code> or <code>2026-12-01</code> - every user on that day"
)


def _parse(message):
    """Returns (uid, username, day, days)."""
    uid = username = day = None
    days = 7
    reply = message.reply_to_message
    if reply and reply.from_user:
        uid = reply.from_user.id
    for arg in message.command[1:]:
        a = arg.strip()
        low = a.lower()
        if fullmatch(r"\d{4}-\d{2}-\d{2}", a):
            day = a
        elif low == "today":
            day = ut.today()
        elif low == "yesterday":
            day = ut.day_offset(1)
        elif a.lstrip("-").isdigit():
            n = int(a)
            if len(a.lstrip("-")) >= 6:
                uid = n
            elif 1 <= n <= 31:
                days = n
        elif a.startswith("@") and len(a) > 1:
            username = a
    return uid, username, day, days


@new_task
async def usage_stats(_, message):
    if Config.DISABLE_USAGE_TRACKING:
        await send_message(message, "<i>Usage tracking is disabled.</i>")
        return
    if database._return or database.db is None:
        await send_message(
            message, "<i>Usage tracking needs DATABASE_URL to be configured.</i>"
        )
        return
    if len(message.command) > 1 and message.command[1].lower() in ("help", "-h"):
        await send_message(message, HELP)
        return
    try:
        uid, username, day, days = _parse(message)
        today_day = ut.today()
        if uid is not None or username:
            info = await ut.get_user_total(uid, username)
            if info is None:
                await send_message(
                    message, "<i>No usage recorded for that user yet.</i>"
                )
                return
            uid = info["_id"]
            since = ut.day_offset(days - 1)
            rows = await ut.get_user_days(uid, since)
            text = ut.render_user(info, uid, rows, days, today_day)
        elif day:
            rows = await ut.get_day(day)
            names = await ut.get_names({d["uid"] for d in rows}) if rows else {}
            text = ut.render_day(day, rows, names)
        else:
            rows = await ut.get_day(today_day)
            totals = await ut.get_all_totals()
            text = ut.render_overview(today_day, rows, {}, totals)
        await send_message(message, text)
    except Exception as e:
        LOGGER.error(f"/usage failed: {e}", exc_info=True)
        await send_message(message, f"<i>Could not read usage data: {e}</i>")
