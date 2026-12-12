from aiogram import Router
from aiogram.types import CallbackQuery

from .. import texts
from ..callbacks import VoteCB
from ..game import Phase
from ..storage import GAMES

router = Router()


@router.callback_query(VoteCB.filter())
async def on_vote(cb: CallbackQuery, callback_data: VoteCB) -> None:
    game = GAMES.get(callback_data.chat_id)
    if game is None or game.phase != Phase.VOTING or game.round != callback_data.round:
        await cb.answer(texts.STALE, show_alert=True)
        return

    voter = game.players.get(cb.from_user.id)
    if voter is None:
        await cb.answer(texts.NOT_PLAYER, show_alert=True)
        return
    if not voter.alive:
        await cb.answer(texts.DEAD, show_alert=True)
        return

    target = game.players.get(callback_data.target)
    if target is None or not target.alive:
        await cb.answer(texts.WRONG_TARGET, show_alert=True)
        return
    if target.user_id == voter.user_id:
        await cb.answer(texts.NO_SELF_VOTE, show_alert=True)
        return

    game.day_votes[voter.user_id] = target.user_id  # ovozni o'zgartirish mumkin
    await cb.answer(texts.VOTED.format(name=target.name))

    if game.vote_complete():
        game.vote_done.set()
