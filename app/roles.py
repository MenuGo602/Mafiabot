import random
from enum import Enum


class Role(str, Enum):
    CIVILIAN = "civilian"
    MAFIA = "mafia"
    DOCTOR = "doctor"
    SHERIFF = "sheriff"


ROLE_NAMES = {
    Role.CIVILIAN: "👤 Tinch aholi",
    Role.MAFIA: "🕵️ Mafiya",
    Role.DOCTOR: "👨‍⚕️ Shifokor",
    Role.SHERIFF: "🕴 Komissar",
}


def build_roles(n: int) -> list[Role]:
    """n ta o'yinchi uchun aralashtirilgan rollar ro'yxatini qaytaradi."""
    mafia_count = max(1, n // 4)
    roles = [Role.MAFIA] * mafia_count
    if n >= 4:
        roles.append(Role.DOCTOR)
    if n >= 5:
        roles.append(Role.SHERIFF)
    roles += [Role.CIVILIAN] * (n - len(roles))
    random.shuffle(roles)
    return roles
