from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from .callbacks import LobbyCB, NightCB, VoteCB
from .game import Game, Player
from .roles import Role


def lobby_kb() -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    b.button(text="✅ Qo'shilish", callback_data=LobbyCB(action="join"))
    b.button(text="🚪 Chiqish", callback_data=LobbyCB(action="leave"))
    b.button(text="▶️ Boshlash", callback_data=LobbyCB(action="start"))
    b.adjust(2, 1)
    return b.as_markup()


def night_kb(game: Game, actor: Player, action: str) -> InlineKeyboardMarkup:
    targets = game.alive()
    if action == "kill":
        targets = [p for p in targets if p.role != Role.MAFIA]
    elif action == "check":
        targets = [p for p in targets if p.user_id != actor.user_id]

    b = InlineKeyboardBuilder()
    for p in targets:
        b.button(
            text=p.name,
            callback_data=NightCB(
                chat_id=game.chat_id, round=game.round, action=action, target=p.user_id
            ),
        )
    b.adjust(2)
    return b.as_markup()


def vote_kb(game: Game) -> InlineKeyboardMarkup:
    b = InlineKeyboardBuilder()
    for p in game.alive():
        b.button(
            text=p.name,
            callback_data=VoteCB(chat_id=game.chat_id, round=game.round, target=p.user_id),
        )
    b.adjust(2)
    return b.as_markup()
