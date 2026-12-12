from aiogram.filters.callback_data import CallbackData


class LobbyCB(CallbackData, prefix="lobby"):
    action: str  # join | leave | start


class NightCB(CallbackData, prefix="night"):
    chat_id: int
    round: int
    action: str  # kill | heal | check
    target: int


class VoteCB(CallbackData, prefix="vote"):
    chat_id: int
    round: int
    target: int
