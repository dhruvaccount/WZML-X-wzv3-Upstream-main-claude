from aiofiles.os import remove, path as aiopath
from asyncio import sleep, TimeoutError
from html import escape
from time import time
from aiohttp.client_exceptions import ClientError
from aioqbt.exc import AQError
from psutil import disk_usage

from ... import (
    task_dict,
    task_dict_lock,
    intervals,
    qb_torrents,
    qb_listener_lock,
    LOGGER,
    DOWNLOAD_DIR,
)
from ...core.config_manager import Config
from ...core.torrent_manager import TorrentManager
from ..ext_utils.bot_utils import new_task
from ..ext_utils.files_utils import clean_unwanted
from ..ext_utils.status_utils import (
    get_readable_file_size,
    get_readable_time,
    get_task_by_gid,
)
from ..ext_utils.task_manager import stop_duplicate_check, limit_checker
from ..mirror_leech_utils.status_utils.qbit_status import QbittorrentStatus
from ..telegram_helper.message_utils import update_status_message


async def _qb_error_reason(tor):
    """qBittorrent only reports a bare "error" state. Collect the real cause
    (best effort, never raises) so the user and the logs show what happened."""
    details = []
    try:
        free = disk_usage(DOWNLOAD_DIR).free
        size = getattr(tor, "total_size", 0) or getattr(tor, "size", 0) or 0
        details.append(
            f"Free disk: {get_readable_file_size(free)} | Torrent: {get_readable_file_size(size)}"
        )
        if size and free < size:
            details.append("Free disk space is smaller than the torrent")
    except Exception as e:
        LOGGER.error(f"qB error check (disk): {e}")
    try:
        save_path = getattr(tor, "save_path", "")
        if save_path and not await aiopath.exists(save_path):
            details.append("Download folder no longer exists (removed by another task?)")
    except Exception as e:
        LOGGER.error(f"qB error check (folder): {e}")
    try:
        logs = await TorrentManager.qbittorrent.log.get_main()
        name = (getattr(tor, "name", "") or "")[:40].lower()
        keys = (
            "file error",
            "i/o",
            "no space",
            "space left",
            "permission",
            "denied",
            "too long",
            "read-only",
            "disk",
        )
        mine, other = [], []
        for entry in list(logs)[-500:]:
            msg = getattr(entry, "message", None)
            if msg is None:
                msg = entry.get("message", "") if hasattr(entry, "get") else str(entry)
            msg = str(msg)
            low = msg.lower()
            if name and name in low:
                mine.append(msg)
            elif any(k in low for k in keys):
                other.append(msg)
        for msg in (mine or other)[-2:]:
            details.append("qB log: " + msg.strip()[:220])
    except Exception as e:
        LOGGER.error(f"qB error check (log): {e}")
    LOGGER.error(
        f"qBittorrent error state for {getattr(tor, 'name', '?')}: "
        f"{' || '.join(details) or 'no details'}"
    )
    if not details:
        return "qBittorrent reported an error (cause unknown)"
    return "qBittorrent reported an error | " + escape(" | ".join(details))[:700]


async def _remove_torrent(hash_, tag):
    if TorrentManager.qbittorrent is None:
        await TorrentManager.ensure_qbit()
    if TorrentManager.qbittorrent is None:
        async with qb_listener_lock:
            if tag in qb_torrents:
                del qb_torrents[tag]
        return
    await TorrentManager.qbittorrent.torrents.delete([hash_], True)
    async with qb_listener_lock:
        if tag in qb_torrents:
            del qb_torrents[tag]
    await TorrentManager.qbittorrent.torrents.delete_tags([tag])


@new_task
async def _on_download_error(err, tor, button=None, is_limit=False):
    LOGGER.info(f"Cancelling Download: {tor.name}")
    ext_hash = tor.hash
    if task := await get_task_by_gid(ext_hash[:12]):
        await task.listener.on_download_error(err, button, is_limit)
    await TorrentManager.qbittorrent.torrents.stop([ext_hash])
    await sleep(0.3)
    await _remove_torrent(ext_hash, tor.tags[0])


@new_task
async def _on_seed_finish(tor):
    ext_hash = tor.hash
    LOGGER.info(f"Cancelling Seed: {tor.name}")
    if task := await get_task_by_gid(ext_hash[:12]):
        msg = f"Seeding stopped with Ratio: {round(tor.ratio, 3)} and Time: {get_readable_time(int(tor.seeding_time.total_seconds() or '0'))}"
        await task.listener.on_upload_error(msg)
    await _remove_torrent(ext_hash, tor.tags[0])


@new_task
async def _stop_duplicate(tor):
    if task := await get_task_by_gid(tor.hash[:12]):
        if task.listener.stop_duplicate:
            task.listener.name = tor.content_path.rsplit("/", 1)[-1].rsplit(".!qB", 1)[
                0
            ]
            msg, button = await stop_duplicate_check(task.listener)
            if msg:
                await _on_download_error(msg, tor, button)


@new_task
async def _size_check(tor, tag):
    if task := await get_task_by_gid(tor.hash[:12]):
        if task.listener.select and not task.listener.files_selected:
            if tag in qb_torrents:
                qb_torrents[tag]["size_check"] = False
            return
        task.listener.size = tor.size
        mmsg = await limit_checker(task.listener)
        if mmsg:
            await _on_download_error(mmsg, tor, is_limit=True)


@new_task
async def _on_download_complete(tor):
    ext_hash = tor.hash
    tag = tor.tags[0]
    if task := await get_task_by_gid(ext_hash[:12]):
        if not task.listener.seed:
            await TorrentManager.qbittorrent.torrents.stop([ext_hash])
        if task.listener.select:
            await clean_unwanted(task.listener.dir)
            path = tor.content_path.rsplit("/", 1)[0]
            res = await TorrentManager.qbittorrent.torrents.files(ext_hash)
            for f in res:
                if f.priority == 0 and await aiopath.exists(f"{path}/{f.name}"):
                    try:
                        await remove(f"{path}/{f.name}")
                    except Exception:
                        pass
        await task.listener.on_download_complete()
        if intervals["stopAll"]:
            return
        if task.listener.seed and not task.listener.is_cancelled:
            async with task_dict_lock:
                if task.listener.mid in task_dict:
                    removed = False
                    task_dict[task.listener.mid] = QbittorrentStatus(
                        task.listener, True
                    )
                else:
                    removed = True
            if removed:
                await _remove_torrent(ext_hash, tag)
                return
            async with qb_listener_lock:
                if tag in qb_torrents:
                    qb_torrents[tag]["seeding"] = True
                else:
                    return
            await update_status_message(task.listener.message.chat.id)
            LOGGER.info(f"Seeding started: {tor.name} - Hash: {ext_hash}")
        else:
            await _remove_torrent(ext_hash, tag)
    else:
        await _remove_torrent(ext_hash, tag)


@new_task
async def _qb_listener():
    while True:
        async with qb_listener_lock:
            try:
                if TorrentManager.qbittorrent is None:
                    raise AttributeError("qbittorrent is None")
                torrents = await TorrentManager.qbittorrent.torrents.info()
                if len(torrents) == 0:
                    intervals["qb"] = ""
                    break
                for tor_info in torrents:
                    tag = tor_info.tags[0] if tor_info.tags else None
                    if tag not in qb_torrents:
                        continue
                    state = tor_info.state
                    if state == "metaDL":
                        qb_torrents[tag]["stalled_time"] = time()
                        if (
                            Config.TORRENT_TIMEOUT
                            and time() - qb_torrents[tag]["start_time"]
                            >= Config.TORRENT_TIMEOUT
                        ):
                            await _on_download_error("Dead Torrent!", tor_info)
                        else:
                            await TorrentManager.qbittorrent.torrents.reannounce(
                                [tor_info.hash]
                            )
                    elif state == "downloading":
                        qb_torrents[tag]["stalled_time"] = time()
                        if not qb_torrents[tag]["stop_dup_check"]:
                            qb_torrents[tag]["stop_dup_check"] = True
                            await _stop_duplicate(tor_info)
                        if not qb_torrents[tag]["size_check"]:
                            qb_torrents[tag]["size_check"] = True
                            await _size_check(tor_info, tag)
                    elif state == "stalledDL":
                        if (
                            not qb_torrents[tag]["rechecked"]
                            and 0.99989999999999999 < tor_info.progress < 1
                        ):
                            msg = f"Force recheck - Name: {tor_info.name} Hash: "
                            msg += f"{tor_info.hash} Downloaded Bytes: {tor_info.downloaded} "
                            msg += f"Size: {tor_info.size} Total Size: {tor_info.total_size}"
                            LOGGER.warning(msg)
                            # Automatic recheck disabled: disk verification is very slow
                            # on high I/O load. Continue/reannounce instead.
                            await TorrentManager.qbittorrent.torrents.reannounce(
                                [tor_info.hash]
                            )
                            qb_torrents[tag]["rechecked"] = True
                        elif (
                            Config.TORRENT_TIMEOUT
                            and time() - qb_torrents[tag]["stalled_time"]
                            >= Config.TORRENT_TIMEOUT
                        ):
                            await _on_download_error("Dead Torrent!", tor_info)
                        else:
                            await TorrentManager.qbittorrent.torrents.reannounce(
                                [tor_info.hash]
                            )
                    elif state == "missingFiles":
                        await TorrentManager.qbittorrent.torrents.recheck(
                            [tor_info.hash]
                        )
                    elif state == "error":
                        await _on_download_error(
                            await _qb_error_reason(tor_info), tor_info
                        )
                    elif (
                        int(tor_info.completion_on.timestamp()) != -1
                        and not qb_torrents[tag]["uploaded"]
                        and state
                        in [
                            "queuedUP",
                            "stalledUP",
                            "uploading",
                            "forcedUP",
                        ]
                    ):
                        qb_torrents[tag]["uploaded"] = True
                        await _on_download_complete(tor_info)
                    elif (
                        state in ["stoppedUP", "stoppedDL"]
                        and qb_torrents[tag]["seeding"]
                    ):
                        qb_torrents[tag]["seeding"] = False
                        await _on_seed_finish(tor_info)
                        await sleep(0.5)
            except (ClientError, TimeoutError, Exception, AQError) as e:
                if "NoneType" in str(e) or "None" in str(e):
                    LOGGER.warning(f"QBittorrent unavailable: {e}")
                else:
                    LOGGER.error(str(e))
                await TorrentManager.ensure_qbit()
        await sleep(3)


async def on_download_start(tag):
    async with qb_listener_lock:
        qb_torrents[tag] = {
            "start_time": time(),
            "stalled_time": time(),
            "stop_dup_check": False,
            "size_check": False,
            "rechecked": False,
            "uploaded": False,
            "seeding": False,
        }
        if not intervals["qb"]:
            intervals["qb"] = await _qb_listener()
