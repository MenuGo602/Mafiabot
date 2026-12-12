from .game import Game

# chat_id -> Game. Hozircha xotirada saqlanadi (bot qayta ishga tushsa, o'yinlar yo'qoladi).
GAMES: dict[int, Game] = {}
