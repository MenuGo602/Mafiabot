from __future__ import annotations

import asyncio
import random
from collections import Counter
from dataclasses import dataclass, field
from enum import Enum
from html import escape

from .roles import Role


class Phase(str, Enum):
    LOBBY = "lobby"
    NIGHT = "night"
    DAY = "day"
    VOTING = "voting"
    ENDED = "ended"


@dataclass
class Player:
    user_id: int
    name: str
    role: Role | None = None
    alive: bool = True

    @property
    def mention(self) -> str:
        return f'<a href="tg://user?id={self.user_id}">{escape(self.name)}</a>'


@dataclass
class Game:
    chat_id: int
    host_id: int
    phase: Phase = Phase.LOBBY
    round: int = 0
    players: dict[int, Player] = field(default_factory=dict)

    # Tun harakatlari
    mafia_votes: dict[int, int] = field(default_factory=dict)  # mafiya -> nishon
    doctor_target: int | None = None
    sheriff_target: int | None = None

    # Kunduzgi ovoz berish
    day_votes: dict[int, int] = field(default_factory=dict)  # ovoz beruvchi -> nishon

    night_done: asyncio.Event = field(default_factory=asyncio.Event)
    vote_done: asyncio.Event = field(default_factory=asyncio.Event)
    task: asyncio.Task | None = None

    # ---------- o'yinchilar ----------
    def add_player(self, user_id: int, name: str) -> bool:
        if user_id in self.players:
            return False
        self.players[user_id] = Player(user_id, name)
        return True

    def alive(self) -> list[Player]:
        return [p for p in self.players.values() if p.alive]

    def alive_with(self, role: Role) -> list[Player]:
        return [p for p in self.alive() if p.role == role]

    # ---------- tun ----------
    def reset_night(self) -> None:
        self.mafia_votes.clear()
        self.doctor_target = None
        self.sheriff_target = None
        self.night_done.clear()

    def night_complete(self) -> bool:
        if not all(m.user_id in self.mafia_votes for m in self.alive_with(Role.MAFIA)):
            return False
        if self.alive_with(Role.DOCTOR) and self.doctor_target is None:
            return False
        if self.alive_with(Role.SHERIFF) and self.sheriff_target is None:
            return False
        return True

    def mafia_target(self) -> int | None:
        if not self.mafia_votes:
            return None
        counts = Counter(self.mafia_votes.values())
        top = max(counts.values())
        return random.choice([t for t, c in counts.items() if c == top])

    # ---------- kun ----------
    def reset_votes(self) -> None:
        self.day_votes.clear()
        self.vote_done.clear()

    def vote_complete(self) -> bool:
        return all(p.user_id in self.day_votes for p in self.alive())

    def vote_result(self) -> int | None:
        """Eng ko'p ovoz olgan o'yinchi. Teng bo'lsa yoki ovoz yo'q bo'lsa — None."""
        if not self.day_votes:
            return None
        counts = Counter(self.day_votes.values())
        top = max(counts.values())
        leaders = [t for t, c in counts.items() if c == top]
        return leaders[0] if len(leaders) == 1 else None

    # ---------- g'alaba ----------
    def winner(self) -> str | None:
        mafia = len(self.alive_with(Role.MAFIA))
        others = len(self.alive()) - mafia
        if mafia == 0:
            return "town"
        if mafia >= others:
            return "mafia"
        return None
