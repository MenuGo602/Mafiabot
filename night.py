from contextlib import suppress

from aiogram import Router
from aiogram.exceptions import TelegramAPIError
from aiogram.types import CallbackQuery, Message

from .. import texts
from ..callbacks import NightCB
from ..game import Phase
from ..roles import Role
from ..storage import GAMES

router = Router()


@router.callback_query(NightCB.filter())
async def on_night_action(cb: CallbackQuery, callback_data: NightCB) -> None:
    game = GAMES.get(callback_data.chat_id)
    if game is None or game.phase != Phase.NIGHT or game.round != callback_data.round:
        await cb.answer(texts.STALE, show_alert=True)
        return

    actor = game.players.get(cb.from_user.id)
    if actor is None:
        await cb.answer(texts.NOT_PLAYER, show_alert=True)
        return
    if not actor.alive:
        await cb.answer(texts.DEAD, show_alert=True)
        return

    target = game.players.get(callback_data.target)
    if target is None or not target.alive:
        await cb.answer(texts.WRONG_TARGET, show_alert=True)
        return

    action = callback_data.action
    extra = ""

    if action == "kill" and actor.role == Role.MAFIA:
        if actor.user_id in game.mafia_votes:
            await cb.answer(texts.ALREADY_ACTED, show_alert=True)
            return
        if target.role == Role.MAFIA:
            await cb.answer(texts.WRONG_TARGET, show_alert=True)
            return
        game.mafia_votes[actor.user_id] = target.user_id

    elif action == "heal" and actor.role == Role.DOCTOR:
        if game.doctor_target is not None:
            await cb.answer(texts.ALREADY_ACTED, show_alert=True)
            return
        game.doctor_target = target.user_id

    elif action == "check" and actor.role == Role.SHERIFF:
        if game.sheriff_target is not None:
            await cb.answer(texts.ALREADY_ACTED, show_alert=True)
            return
        if target.user_id == actor.user_id:
            await cb.answer(texts.WRONG_TARGET, show_alert=True)
            return
        game.sheriff_target = target.user_id
        template = texts.CHECK_MAFIA if target.role == Role.MAFIA else texts.CHECK_NOT_MAFIA
        extra = "\n" + template.format(name=target.mention)

    else:
        await cb.answer(texts.WRONG_TARGET, show_alert=True)
        return

    await cb.answer()
    if isinstance(cb.message, Message):
        with suppress(TelegramAPIError):
            await cb.message.edit_text(
                texts.CHOICE_SAVED.format(name=target.mention) + extra, reply_markup=None
            )

    if game.night_complete():
        game.night_done.set()
