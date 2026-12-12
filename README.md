# 🎭 Mafia Bot

Telegram guruhlarida **Mafia** o'yinini o'ynatadigan bot (Python + aiogram 3).

## Imkoniyatlar (v0.1)

- `/game` — guruhda o'yin ochish, tugma orqali qo'shilish / chiqish / boshlash
- Rollar: Mafiya, Shifokor, Komissar, Tinch aholi (o'yinchilar soniga qarab avtomatik)
- Rollar shaxsiy xabarda yuboriladi
- Tun (rollar harakati) → Kun (muhokama) → Ovoz berish sikli
- `/cancel` — o'yinni bekor qilish, `/rules` — qoidalar

## Ishga tushirish

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # BOT_TOKEN ni @BotFather dan olib yozing
python -m app.main
```

Python 3.10+ kerak.

## Foydalanish

1. Botni guruhga qo'shing.
2. Har bir o'yinchi botga shaxsiy xabarda **/start** bosadi (aks holda bot rol yubora olmaydi).
3. Guruhda `/game` yuboring, o'yinchilar **Qo'shilish** tugmasini bosadi.
4. O'yin egasi **Boshlash** tugmasini bosadi.

## Railway'ga deploy

1. Repozitoriyni GitHub'ga yuklang.
2. Railway → New Project → Deploy from GitHub repo.
3. Variables bo'limiga `BOT_TOKEN` qo'shing.
4. `Procfile` (`worker: python -m app.main`) avtomatik ishlatiladi.

## Loyiha tuzilmasi

```
app/
  main.py        # kirish nuqtasi
  config.py      # .env sozlamalari
  roles.py       # rollar va taqsimlash
  game.py        # Game / Player / g'alaba mantig'i
  engine.py      # tun-kun-ovoz berish sikli
  keyboards.py   # inline tugmalar
  callbacks.py   # callback data
  texts.py       # barcha matnlar (o'zbekcha)
  storage.py     # faol o'yinlar (hozircha xotirada)
  handlers/      # start, lobby, night, day
```

## Keyingi qadamlar

- [ ] PostgreSQL: o'yinlar tarixi, statistika, reyting
- [ ] Yangi rollar (Don, Qotil, Sevgilisi...)
- [ ] Guruh sozlamalari (vaqtlar, rollar to'plami)
- [ ] Bot qayta ishga tushganda o'yinlarni tiklash
