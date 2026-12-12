import asyncio
import random
from contextlib import suppress

from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramAPIError, TelegramBadRequest
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from .. import config, texts
from ..callbacks import LobbyCB
from ..engine import run_game
from ..game import Game, Phase
from ..keyboards import lobby_kb
from ..roles import ROLE_NAMES, Role, build_roles
from ..storage import GAMES

router = Router()
router.message.filter(F.chat.type.in_({"group", "supergroup"}))


def render_lobby(game: Game) -> str:
    players = "\n".join(f"{i}. {p.mention}" for i, p in enumerate(game.players.values(), 1))
    return texts.LOBBY.format(
        count=len(game.players), max=config.MAX_PLAYERS, players=players, min=config.MIN_PLAYERS
    )


def role_message(game: Game, player) -> str:
    text = texts.ROLE_DM.format(role=ROLE_NAMES[player.role], desc=texts.ROLE_DESC[player.role])
    if player.role == Role.MAFIA:
        mates = [
            m.mention
            for m in game.players.values()
            if m.role == Role.MAFIA and m.user_id != player.user_id
        ]
        if mates:
            text += texts.MAFIA_TEAM.format(names=", ".join(mates))
    return text


def _msg(cb: CallbackQuery) -> Message | None:
    return cb.message if isinstance(cb.message, Message) else None


async def _refresh(msg: Message, game: Game) -> None:
    with suppress(TelegramBadRequest):
        await msg.edit_text(render_lobby(game), reply_markup=lobby_kb())


# ---------------- /game ----------------
@router.message(Command("game"))
async def cmd_game(message: Message) -> None:
    if message.from_user is None:
        return
    if message.chat.id in GAMES:
        await message.answer(texts.GAME_EXISTS)
        return

    game = Game(chat_id=message.chat.id, host_id=message.from_user.id)
    game.add_player(message.from_user.id, message.from_user.full_name)
    GAMES[message.chat.id] = game
    await message.answer(render_lobby(game), reply_markup=lobby_kb())


# ---------------- /cancel ----------------
@router.message(Command("cancel"))
async def cmd_cancel(message: Message, bot: Bot) -> None:
    game = GAMES.get(message.chat.id)
    if game is None or message.from_user is None:
        return

    is_host = message.from_user.id == game.host_id
    member = await bot.get_chat_member(message.chat.id, message.from_user.id)
    if not is_host and member.status not in ("administrator", "creator"):
        await message.answer(texts.NO_PERMISSION)
        return

    if game.task:
        game.task.cancel()
    game.phase = Phase.ENDED
    GAMES.pop(message.chat.id, None)
    await message.answer(texts.CANCELLED)


# ---------------- tugmalar ----------------
@router.callback_query(LobbyCB.filter(F.action == "join"))
async def on_join(cb: CallbackQuery) -> None:
    msg = _msg(cb)
    game = GAMES.get(msg.chat.id) if msg else None
    if msg is None or game is None or game.phase != Phase.LOBBY:
        await cb.answer(texts.NOT_IN_LOBBY, show_alert=True)
        return
    if len(game.players) >= config.MAX_PLAYERS:
        await cb.answer(texts.GAME_FULL, show_alert=True)
        return
    if not game.add_player(cb.from_user.id, cb.from_user.full_name):
        await cb.answer(texts.ALREADY_JOINED)
        return

    await cb.answer()
    await _refresh(msg, game)


@router.callback_query(LobbyCB.filter(F.action == "leave"))
async def on_leave(cb: CallbackQuery) -> None:
    msg = _msg(cb)
    game = GAMES.get(msg.chat.id) if msg else None
    if msg is None or game is None or game.phase != Phase.LOBBY:
        await cb.answer(texts.NOT_IN_LOBBY, show_alert=True)
        return
    if cb.from_user.id == game.host_id:
        await cb.answer(texts.HOST_CANT_LEAVE, show_alert=True)
        return
    if game.players.pop(cb.from_user.id, None) is None:
        await cb.answer(texts.NOT_PLAYER)
        return

    await cb.answer(texts.LEFT)
    await _refresh(msg, game)


@router.callback_query(LobbyCB.filter(F.action == "start"))
async def on_start(cb: CallbackQuery, bot: Bot) -> None:
    msg = _msg(cb)
    game = GAMES.get(msg.chat.id) if msg else None
    if msg is None or game is None or game.phase != Phase.LOBBY:
        await cb.answer(texts.NOT_IN_LOBBY, show_alert=True)
        return
    if cb.from_user.id != game.host_id:
        await cb.answer(texts.ONLY_HOST, show_alert=True)
        return
    if len(game.players) < config.MIN_PLAYERS:
        await cb.answer(texts.NOT_ENOUGH.format(min=config.MIN_PLAYERS), show_alert=True)
        return

    await cb.answer()

    # Rollarni taqsimlash
    players = list(game.players.values())
    random.shuffle(players)
    for player, role in zip(players, build_roles(len(players))):
        player.role = role

    # Rollarni shaxsiy xabarda yuborish
    failed = []
    for player in players:
        try:
            await bot.send_message(player.user_id, role_message(game, player))
        except TelegramAPIError:
            failed.append(player)

    if failed:
        GAMES.pop(game.chat_id, None)
        bot_username = (await bot.me()).username
        with suppress(TelegramBadRequest):
            await msg.edit_text(
                texts.START_FAILED.format(
                    names="\n".join(f"• {p.mention}" for p in failed), bot=bot_username
                ),
                reply_markup=None,
            )
        return

    with suppress(TelegramBadRequest):
        await msg.edit_text(texts.GAME_STARTED.format(count=len(players)), reply_markup=None)

    game.task = asyncio.create_task(run_game(bot, game))
