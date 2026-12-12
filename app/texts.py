from .roles import Role

START = (
    "👋 Salom! Men <b>Mafia</b> o'yinini boshqaradigan botman.\n\n"
    "1️⃣ Meni guruhga qo'shing\n"
    "2️⃣ Har bir o'yinchi menga shu yerda /start bosgan bo'lishi shart "
    "(rollar shaxsiy xabarda yuboriladi)\n"
    "3️⃣ Guruhda /game buyrug'ini yuboring\n\n"
    "Qoidalar: /rules"
)

ONLY_GROUPS = "Bu buyruq faqat guruhda ishlaydi. Meni guruhga qo'shing va /game yuboring."

RULES = (
    "📖 <b>Mafia qoidalari</b>\n\n"
    "🕵️ <b>Mafiya</b> — har tun bitta o'yinchini yo'q qiladi\n"
    "👨‍⚕️ <b>Shifokor</b> — har tun bitta o'yinchini qutqaradi\n"
    "🕴 <b>Komissar</b> — har tun bitta o'yinchini tekshiradi (mafiyami yoki yo'qmi)\n"
    "👤 <b>Tinch aholi</b> — kunduzi muhokama qilib mafiyani topadi\n\n"
    "Tun → Kun (muhokama) → Ovoz berish.\n"
    "Mafiya qolmasa — <b>tinch aholi</b> yutadi.\n"
    "Mafiya soni qolganlarga teng bo'lsa — <b>mafiya</b> yutadi."
)

ROLE_DESC = {
    Role.CIVILIAN: "Kunduzi muhokama qiling va mafiyani toping. Tunda hech narsa qilmaysiz.",
    Role.MAFIA: "Har tun bitta o'yinchini tanlang. Jamoadoshlaringiz bilan kelishib oling.",
    Role.DOCTOR: "Har tun bitta o'yinchini (o'zingizni ham) mafiyadan himoya qilasiz.",
    Role.SHERIFF: "Har tun bitta o'yinchini tanlab, uning mafiya yoki yo'qligini bilasiz.",
}

# ---------- lobby ----------
GAME_EXISTS = "⚠️ Bu guruhda o'yin allaqachon bor. To'xtatish: /cancel"
LOBBY = (
    "🎭 <b>Mafia o'yini</b>\n\n"
    "O'yinchilar ({count}/{max}):\n{players}\n\n"
    "Boshlash uchun kamida {min} kishi kerak. "
    "Boshlash tugmasini faqat o'yinni ochgan kishi bosa oladi."
)
ALREADY_JOINED = "Siz allaqachon ro'yxatdasiz."
GAME_FULL = "O'yin to'lgan."
NOT_IN_LOBBY = "Bu o'yin endi qo'shilishga ochiq emas."
ONLY_HOST = "Faqat o'yinni ochgan kishi boshlay oladi."
HOST_CANT_LEAVE = "O'yin egasi chiqib keta olmaydi. Bekor qilish: /cancel"
LEFT = "Siz ro'yxatdan chiqdingiz."
NOT_ENOUGH = "Kamida {min} o'yinchi kerak."
START_FAILED = (
    "❌ O'yin boshlanmadi. Quyidagi o'yinchilar botga shaxsiy xabarda /start bosmagan:\n"
    "{names}\n\n"
    "Ular <a href=\"https://t.me/{bot}\">@{bot}</a> ga o'tib /start bosishsin, "
    "keyin /game ni qayta yuboring."
)
GAME_STARTED = "🎬 <b>O'yin boshlandi!</b> Rollar shaxsiy xabarda yuborildi. Ishtirokchilar: {count} kishi."

ROLE_DM = "🎭 Sizning rolingiz: <b>{role}</b>\n\n{desc}"
MAFIA_TEAM = "\n\n🕵️ Mafiya jamoasi: {names}"

# ---------- tun ----------
NIGHT_STARTED = (
    "🌙 <b>{n}-tun.</b> Shahar uyquga ketdi...\n"
    "Maxsus rollar shaxsiy xabarga qarasin ({sec} soniya)."
)
PROMPT_KILL = "🌙 Kimni yo'q qilamiz?"
PROMPT_HEAL = "🌙 Kimni qutqaramiz?"
PROMPT_CHECK = "🌙 Kimni tekshiramiz?"
CHOICE_SAVED = "✅ Tanlovingiz qabul qilindi: <b>{name}</b>"
CHECK_MAFIA = "🔎 <b>{name}</b> — MAFIYA!"
CHECK_NOT_MAFIA = "🔎 <b>{name}</b> — mafiya emas."

NIGHT_QUIET = "☀️ Tong otdi. Bu tun hech kim zarar ko'rmadi."
NIGHT_SAVED = "☀️ Tong otdi. Mafiya hujum qildi, lekin shifokor qurbonni qutqarib qoldi!"
NIGHT_KILLED = "☀️ Tong otdi. Bu tun {mention} o'ldirildi. U — <b>{role}</b> edi."

# ---------- kun ----------
DAY_STARTED = (
    "🗣 <b>{n}-kun.</b> Muhokama boshlandi ({sec} soniya).\n\n"
    "Tirik o'yinchilar:\n{players}"
)
VOTE_STARTED = "🗳 <b>Ovoz berish!</b> Kimni osamiz? ({sec} soniya)"
VOTED = "Ovozingiz: {name}"
VOTE_NO_RESULT = "⚖️ Ovozlar teng bo'ldi yoki hech kim ovoz bermadi. Bugun hech kim osilmaydi."
VOTE_EXECUTED = "⚖️ Shahar qarori: {mention} osildi. U — <b>{role}</b> edi."

# ---------- tugash ----------
WIN_TOWN = "🏆 <b>Tinch aholi g'alaba qozondi!</b> Mafiya yo'q qilindi."
WIN_MAFIA = "🏆 <b>Mafiya g'alaba qozondi!</b> Shahar ularning qo'liga o'tdi."
ROLES_REVEAL = "\n\n<b>Rollar:</b>\n{lines}"

# ---------- xatolar / boshqa ----------
STALE = "Bu tugma eskirgan."
NOT_PLAYER = "Siz bu o'yinda ishtirok etmayapsiz."
DEAD = "Siz o'yindan chiqqansiz."
WRONG_TARGET = "Bu o'yinchini tanlab bo'lmaydi."
ALREADY_ACTED = "Siz allaqachon tanlov qilgansiz."
NO_SELF_VOTE = "O'zingizga ovoz bera olmaysiz."
NO_PERMISSION = "Faqat o'yin egasi yoki guruh admini bekor qila oladi."
CANCELLED = "🛑 O'yin bekor qilindi."
ERROR = "⚠️ O'yinda kutilmagan xatolik yuz berdi. O'yin to'xtatildi."
