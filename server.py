from flask import Flask, jsonify, redirect
from flask_cors import CORS
import sqlite3
import requests

app = Flask(__name__)
CORS(app) # Saytingiz bu serverdan ma'lumot olishi uchun ruxsat

# Sizning bot tokeningiz
BOT_TOKEN = "8799029662:AAGe0rydTjBmppKobgO5sbvigQTWBo0FnTc"

# 1. Bazadagi menyuni saytga jo'natuvchi yo'lak (API)
@app.route('/api/menu', methods=['GET'])
def get_menu():
    conn = sqlite3.connect('yakkasaroy.db')
    cursor = conn.cursor()
    # Bazadan hamma taomlarni o'qib olamiz
    cursor.execute("SELECT name, price, category, photo_id FROM menu")
    rows = cursor.fetchall()
    conn.close()

    menu_list = []
    for row in rows:
        menu_list.append({
            "n": row[0],
            "p": row[1],
            "c": row[2],
            # Saytga rasmni ochish uchun maxsus manzil beramiz
            "i": f"http://127.0.0.1:5000/api/image/{row[3]}" 
        })
    
    return jsonify(menu_list)

# 2. Telegramdagi rasmni saytda ochadigan "Sehrli Ko'prik"
@app.route('/api/image/<file_id>')
def get_image(file_id):
    # Telegramdan rasmning asl joylashuvini so'raymiz
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getFile?file_id={file_id}"
    res = requests.get(url).json()
    
    if res.get("ok"):
        file_path = res['result']['file_path']
        # Haqiqiy rasmni saytga yo'naltiramiz
        img_url = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_path}"
        return redirect(img_url)
    
    return "Rasm topilmadi", 404

import os

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)