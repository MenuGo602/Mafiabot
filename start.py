from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from .. import texts

router = Router()


@router.message(CommandStart(), F.chat.type == "private")
async def cmd_start(message: Message) -> None:
    await message.answer(texts.START)


@router.message(Command("rules"))
async def cmd_rules(message: Message) -> None:
    await message.answer(texts.RULES)


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(texts.START)


@router.message(Command("game"), F.chat.type == "private")
async def game_in_private(message: Message) -> None:
    await message.answer(texts.ONLY_GROUPS)
