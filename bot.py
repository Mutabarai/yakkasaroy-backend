import asyncio
import sqlite3
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

# Yakkasaroy botingiz tokeni
BOT_TOKEN = "8799029662:AAGe0rydTjBmppKobgO5sbvigQTWBo0FnTc"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# --- BAZANI YARATISH VA ULASH ---
# Bu qism avtomat ravishda 'yakkasaroy.db' degan baza faylini yaratadi
conn = sqlite3.connect('yakkasaroy.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS menu (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        category TEXT,
        photo_id TEXT
    )
''')
conn.commit()
# --------------------------------

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    text = (
        "👑 <b>Yakkasaroy Admin Paneliga Xush Kelibsiz!</b>\n\n"
        "Yangi taom qo'shish uchun uning chiroyli rasmini va tagiga ma'lumotlarini yozib yuboring.\n\n"
        "📝 <i>Format: Taom nomi, Narxi, Kategoriyasi</i>\n"
        "Masalan: <b>Тандир кабоб, 280000, Иккинчи таомлар</b>"
    )
    await message.answer(text, parse_mode="HTML")

@dp.message(F.photo)
async def handle_photo(message: types.Message):
    photo_id = message.photo[-1].file_id 
    caption = message.caption 

    if not caption:
        await message.answer("❌ Iltimos, rasm bilan birga taom ma'lumotlarini (Nomi, Narxi, Kategoriyasi) ham yozib yuboring!")
        return

    try:
        # Matnni vergul orqali 3 qismga ajratib olamiz
        parts = [p.strip() for p in caption.split(',')]
        
        if len(parts) != 3:
            raise ValueError("Noto'g'ri format")

        name = parts[0]         # 1-qism: Nomi
        price = int(parts[1])   # 2-qism: Narxi (ronda aylanadi)
        category = parts[2]     # 3-qism: Kategoriyasi

        # Ma'lumotlarni bazaga saqlash
        cursor.execute("INSERT INTO menu (name, price, category, photo_id) VALUES (?, ?, ?, ?)",
                       (name, price, category, photo_id))
        conn.commit()

        javob = (
            f"✅ <b>{name}</b> bazaga muvaffaqiyatli saqlandi!\n\n"
            f"💰 Narxi: {price} so'm\n"
            f"📂 Kategoriya: {category}\n\n"
            "<i>Siz qo'shgan taomlar tez orada saytda ko'rinadi!</i>"
        )
        await message.reply(javob, parse_mode="HTML")

    except Exception as e:
        await message.answer("❌ <b>Xatolik yuz berdi!</b>\nFormatni to'g'ri yozganingizga ishonch hosil qiling.\n\n"
                             "To'g'ri format: <b>Ош, 35000, Иккинчи таомлар</b>", parse_mode="HTML")

async def main():
    print("Bot muvaffaqiyatli ishga tushdi va BAZA ulandi!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())