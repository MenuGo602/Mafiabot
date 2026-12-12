import asyncio
import logging
from contextlib import suppress

from aiogram import Bot
from aiogram.exceptions import TelegramAPIError

from . import config, texts
from .game import Game, Phase
from .keyboards import night_kb, vote_kb
from .roles import ROLE_NAMES, Role
from .storage import GAMES

log = logging.getLogger(__name__)


async def safe_send(bot: Bot, chat_id: int, text: str, **kwargs):
    try:
        return await bot.send_message(chat_id, text, **kwargs)
    except TelegramAPIError as e:
        log.warning("send_message(%s) xatolik: %s", chat_id, e)
        return None


async def run_game(bot: Bot, game: Game) -> None:
    """Butun o'yin sikli: tun -> kun -> ovoz berish -> ... -> g'alaba."""
    try:
        while True:
            game.round += 1
            await night_phase(bot, game)
            if await check_end(bot, game):
                return
            await day_phase(bot, game)
            await voting_phase(bot, game)
            if await check_end(bot, game):
                return
    except asyncio.CancelledError:
        raise
    except Exception:
        log.exception("O'yinda xatolik (chat %s)", game.chat_id)
        await safe_send(bot, game.chat_id, texts.ERROR)
    finally:
        game.phase = Phase.ENDED
        if GAMES.get(game.chat_id) is game:
            GAMES.pop(game.chat_id, None)


# ---------------- TUN ----------------
async def night_phase(bot: Bot, game: Game) -> None:
    game.reset_night()
    game.phase = Phase.NIGHT
    await safe_send(
        bot,
        game.chat_id,
        texts.NIGHT_STARTED.format(n=game.round, sec=config.NIGHT_SECONDS),
    )

    prompts = {
        Role.MAFIA: ("kill", texts.PROMPT_KILL),
        Role.DOCTOR: ("heal", texts.PROMPT_HEAL),
        Role.SHERIFF: ("check", texts.PROMPT_CHECK),
    }
    for p in game.alive():
        if p.role in prompts:
            action, prompt = prompts[p.role]
            await safe_send(bot, p.user_id, prompt, reply_markup=night_kb(game, p, action))

    with suppress(asyncio.TimeoutError):
        await asyncio.wait_for(game.night_done.wait(), config.NIGHT_SECONDS)

    await resolve_night(bot, game)


async def resolve_night(bot: Bot, game: Game) -> None:
    target_id = game.mafia_target()
    if target_id is None:
        await safe_send(bot, game.chat_id, texts.NIGHT_QUIET)
        return
    if target_id == game.doctor_target:
        await safe_send(bot, game.chat_id, texts.NIGHT_SAVED)
        return

    victim = game.players[target_id]
    victim.alive = False
    await safe_send(
        bot,
        game.chat_id,
        texts.NIGHT_KILLED.format(mention=victim.mention, role=ROLE_NAMES[victim.role]),
    )


# ---------------- KUN ----------------
async def day_phase(bot: Bot, game: Game) -> None:
    game.phase = Phase.DAY
    players = "\n".join(f"• {p.mention}" for p in game.alive())
    await safe_send(
        bot,
        game.chat_id,
        texts.DAY_STARTED.format(n=game.round, sec=config.DAY_SECONDS, players=players),
    )
    await asyncio.sleep(config.DAY_SECONDS)


async def voting_phase(bot: Bot, game: Game) -> None:
    game.reset_votes()
    game.phase = Phase.VOTING
    msg = await safe_send(
        bot,
        game.chat_id,
        texts.VOTE_STARTED.format(sec=config.VOTE_SECONDS),
        reply_markup=vote_kb(game),
    )

    with suppress(asyncio.TimeoutError):
        await asyncio.wait_for(game.vote_done.wait(), config.VOTE_SECONDS)

    if msg:
        with suppress(TelegramAPIError):
            await msg.edit_reply_markup(reply_markup=None)

    target_id = game.vote_result()
    if target_id is None:
        await safe_send(bot, game.chat_id, texts.VOTE_NO_RESULT)
        return

    victim = game.players[target_id]
    victim.alive = False
    await safe_send(
        bot,
        game.chat_id,
        texts.VOTE_EXECUTED.format(mention=victim.mention, role=ROLE_NAMES[victim.role]),
    )


# ---------------- TUGASH ----------------
async def check_end(bot: Bot, game: Game) -> bool:
    winner = game.winner()
    if winner is None:
        return False

    game.phase = Phase.ENDED
    lines = "\n".join(
        f"{ROLE_NAMES[p.role]} — {p.mention}{'' if p.alive else ' 💀'}"
        for p in game.players.values()
    )
    head = texts.WIN_TOWN if winner == "town" else texts.WIN_MAFIA
    await safe_send(bot, game.chat_id, head + texts.ROLES_REVEAL.format(lines=lines))
    return True
